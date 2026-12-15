import os
from datetime import datetime, timezone
from secrets import compare_digest
from typing import Annotated, Literal

from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel, ConfigDict, StringConstraints
from sqlalchemy import create_engine, select, update
from sqlalchemy.orm import Session

from backend.config import database_url
from backend.gaps import REQUIREMENT_VERSION, ROLE_REQUIREMENTS
from backend.github_import import GitHubImportError, fetch_repository, import_repository
from backend.models import Evidence, Profile, Skill

CAREER_PATHS = tuple(ROLE_REQUIREMENTS)
bearer = HTTPBearer(auto_error=False)


class ProfileInput(BaseModel):
    model_config = ConfigDict(from_attributes=True, extra="forbid")

    name: Annotated[str, StringConstraints(strip_whitespace=True, max_length=120)]
    institution: Annotated[str, StringConstraints(strip_whitespace=True, max_length=160)]
    degree: Annotated[str, StringConstraints(strip_whitespace=True, max_length=100)]
    goals: Annotated[str, StringConstraints(strip_whitespace=True, max_length=2000)]


class ProfileView(ProfileInput):
    career_paths: tuple[str, ...]


class ReviewInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    decision: Literal["accepted", "rejected"]


class EvidenceView(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    source_id: str
    skill_slug: str
    source_title: str
    excerpt: str
    category: str
    observed_at: datetime
    review_status: str
    reviewed_at: datetime | None
    source_type: Literal["fixture", "github"]
    source_url: str | None


class CandidateView(EvidenceView):
    skill_name: str


class SkillView(BaseModel):
    slug: str
    name: str
    evidence: list[EvidenceView]


def create_app(db_url: str | None = None, owner_token: str | None = None) -> FastAPI:
    token = owner_token if owner_token is not None else os.environ["SELFSTUDY_OWNER_TOKEN"]
    if len(token) < 32 or not token.isascii() or any(char.isspace() for char in token):
        raise ValueError("SELFSTUDY_OWNER_TOKEN must contain at least 32 ASCII characters without whitespace")
    engine = create_engine(db_url or database_url(), pool_pre_ping=True)

    def require_owner(
        credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer)],
    ) -> None:
        if credentials is None or not compare_digest(
            credentials.credentials.encode(), token.encode()
        ):
            raise HTTPException(401, "Invalid owner token", headers={"WWW-Authenticate": "Bearer"})

    app = FastAPI(title="SelfStudy AI", dependencies=[Depends(require_owner)])

    def session():
        with Session(engine) as db:
            yield db

    Database = Annotated[Session, Depends(session)]

    def profile_view(profile: Profile) -> ProfileView:
        return ProfileView(**ProfileInput.model_validate(profile).model_dump(), career_paths=CAREER_PATHS)

    @app.get("/api/v1/profile", response_model=ProfileView)
    def get_profile(db: Database):
        return profile_view(db.get_one(Profile, 1))

    @app.put("/api/v1/profile", response_model=ProfileView)
    def save_profile(payload: ProfileInput, db: Database):
        profile = db.get_one(Profile, 1)
        for field, value in payload.model_dump().items():
            setattr(profile, field, value)
        db.commit()
        return profile_view(profile)

    @app.get("/api/v1/evidence/pending", response_model=list[CandidateView])
    def pending_evidence(db: Database):
        rows = db.execute(
            select(Evidence, Skill.name)
            .join(Skill, Evidence.skill_slug == Skill.slug)
            .where(Evidence.review_status == "pending")
            .order_by(Evidence.source_id)
        )
        return [
            CandidateView(**EvidenceView.model_validate(evidence).model_dump(), skill_name=name)
            for evidence, name in rows
        ]

    @app.put("/api/v1/evidence/{source_id}/review", response_model=EvidenceView)
    def review_evidence(source_id: str, payload: ReviewInput, db: Database):
        db.execute(
            update(Evidence)
            .where(Evidence.source_id == source_id, Evidence.review_status == "pending")
            .values(review_status=payload.decision, reviewed_at=datetime.now(timezone.utc))
        )
        evidence = db.get(Evidence, source_id)
        if evidence is None:
            raise HTTPException(404, "Candidate evidence was not found")
        if evidence.review_status != payload.decision:
            raise HTTPException(409, "This candidate already has a different decision")
        result = EvidenceView.model_validate(evidence)
        db.commit()
        return result

    @app.get("/api/v1/skills", response_model=list[SkillView])
    def accepted_skills(db: Database):
        rows = db.execute(
            select(Skill, Evidence)
            .join(Evidence, Evidence.skill_slug == Skill.slug)
            .where(Evidence.review_status == "accepted")
            .order_by(Skill.name, Skill.slug, Evidence.source_id)
        )
        skills = {}
        for skill, evidence in rows:
            if skill.slug not in skills:
                skills[skill.slug] = SkillView(slug=skill.slug, name=skill.name, evidence=[])
            skills[skill.slug].evidence.append(EvidenceView.model_validate(evidence))
        return list(skills.values())

    @app.get("/api/v1/github")
    def github_configuration():
        return {"repository": os.environ.get("SELFSTUDY_GITHUB_REPOSITORY")}

    @app.post("/api/v1/github/refresh")
    def refresh_github(db: Database):
        repository = os.environ.get("SELFSTUDY_GITHUB_REPOSITORY")
        if not repository:
            raise HTTPException(409, "Set SELFSTUDY_GITHUB_REPOSITORY before refreshing.")
        try:
            metadata, languages = fetch_repository(repository, os.environ.get("SELFSTUDY_GITHUB_TOKEN"))
        except GitHubImportError as error:
            raise HTTPException(502, str(error)) from error
        return {"repository": metadata.full_name, "created": import_repository(db, metadata, languages)}

    @app.get("/api/v1/gaps")
    def career_gaps(db: Database):
        results = []
        for role, requirement in ROLE_REQUIREMENTS.items():
            evidence = list(db.scalars(
                select(Evidence).where(
                    Evidence.skill_slug == requirement.skill_slug,
                    Evidence.review_status == "accepted",
                ).order_by(Evidence.source_id)
            ))
            results.append({
                "role": role,
                "skill": requirement.skill_name,
                "rationale": requirement.rationale,
                "requirement_source": requirement.source_url,
                "requirement_version": REQUIREMENT_VERSION,
                "status": "assessment_needed" if evidence else "evidence_needed",
                "evidence": [EvidenceView.model_validate(item) for item in evidence],
            })
        return results

    return app
