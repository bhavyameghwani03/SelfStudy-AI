"""Read language metadata from the one repository configured by the owner."""
import re
from datetime import datetime, timezone

import httpx
from pydantic import BaseModel, PositiveInt, TypeAdapter, ValidationError
from sqlalchemy.dialects.postgresql import insert as postgres_insert
from sqlalchemy.dialects.sqlite import insert as sqlite_insert
from sqlalchemy.orm import Session

from backend.models import Evidence, Skill

REPOSITORY = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9_.-]{1,100}")
LANGUAGES = {"Python": "python", "Java": "java", "JavaScript": "javascript", "TypeScript": "typescript", "SQL": "sql"}
LANGUAGE_BYTES = TypeAdapter(dict[str, int])


class RepositoryMetadata(BaseModel):
    id: PositiveInt
    full_name: str


class GitHubImportError(Exception):
    pass


def fetch_repository(repository: str, token: str | None):
    if not REPOSITORY.fullmatch(repository) or repository.split("/")[1] in {".", ".."}:
        raise GitHubImportError("Configure the GitHub repository as owner/repository.")
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    try:
        with httpx.Client(base_url="https://api.github.com", headers=headers, timeout=8.0) as client:
            metadata = client.get(f"/repos/{repository}")
            metadata.raise_for_status()
            repo = RepositoryMetadata.model_validate(metadata.json())
            if not REPOSITORY.fullmatch(repo.full_name) or repo.full_name.lower() != repository.lower():
                raise GitHubImportError("GitHub returned a different repository. Check the configured name.")
            languages = client.get(f"/repos/{repo.full_name}/languages")
            languages.raise_for_status()
            return repo, LANGUAGE_BYTES.validate_python(languages.json())
    except httpx.HTTPStatusError as error:
        status = error.response.status_code
        if status == 404:
            raise GitHubImportError(
                "GitHub could not find the configured repository or grant access (HTTP 404). "
                "Check the repository name and configure SELFSTUDY_GITHUB_TOKEN for private access."
            ) from error
        raise GitHubImportError(f"GitHub returned HTTP {status}. Check repository access or retry later.") from error
    except (httpx.RequestError, ValidationError, ValueError) as error:
        raise GitHubImportError("GitHub metadata could not be read. Retry the refresh.") from error


def import_repository(db: Session, repo: RepositoryMetadata, languages: dict[str, int]) -> int:
    insert = {"postgresql": postgres_insert, "sqlite": sqlite_insert}[db.get_bind().dialect.name]
    observed_at = datetime.now(timezone.utc)
    created = 0
    for language, slug in sorted(LANGUAGES.items()):
        if languages.get(language, 0) <= 0:
            continue
        db.execute(insert(Skill).values(slug=slug, name=language).on_conflict_do_nothing(
            index_elements=[Skill.slug]
        ))
        source_id = f"github:{repo.id}:{slug}"
        statement = insert(Evidence).values(
            source_id=source_id,
            source_type="github",
            source_url=f"https://github.com/{repo.full_name}",
            skill_slug=slug,
            source_title=repo.full_name,
            excerpt=f"GitHub reported {languages[language]:,} bytes of {language} in this repository.",
            category="claimed",
            observed_at=observed_at,
            review_status="pending",
        ).on_conflict_do_nothing(index_elements=[Evidence.source_id]).returning(Evidence.source_id)
        if db.scalar(statement) is not None:
            created += 1
    db.commit()
    return created
