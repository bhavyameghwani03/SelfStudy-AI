import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from backend.fixtures import seed
from backend.main import create_app


@pytest.fixture
def workspace(tmp_path, monkeypatch):
    url = f"sqlite:///{(tmp_path / 'week-one.db').as_posix()}"
    monkeypatch.setenv("SELFSTUDY_DATABASE_URL", url)
    command.upgrade(Config("alembic.ini"), "head")
    engine = create_engine(url)
    with Session(engine) as db:
        seed(db)
        seed(db)
    token = "test-owner-token-synthetic-fixture-only"
    with TestClient(create_app(url, token)) as client:
        yield client, {"Authorization": f"Bearer {token}"}, engine
    engine.dispose()


def test_owner_profile(workspace):
    client, headers, _ = workspace
    path = "/api/v1/profile"
    assert client.get(path).status_code == 401
    assert client.get(path, headers={"Authorization": "Bearer wrong"}).status_code == 401
    profile = {"name": " Demo Student ", "institution": "Example College", "degree": "B.Tech", "goals": "Practice SQL"}
    response = client.put(path, headers=headers, json=profile)
    assert response.status_code == 200
    assert client.get(path, headers=headers).json() == {
        **profile, "name": "Demo Student", "career_paths": ["AI/ML Engineer", "Software Developer"],
    }
    assert client.put(path, headers=headers, json={**profile, "name": "x" * 121}).status_code == 422


def test_review_preserves_provenance_and_decisions(workspace):
    client, headers, engine = workspace
    pending_path = "/api/v1/evidence/pending"
    skills_path = "/api/v1/skills"
    assert client.get(skills_path, headers=headers).json() == []
    assert len(client.get(pending_path, headers=headers).json()) == 3

    def review(source, decision):
        return client.put(
            f"/api/v1/evidence/{source}/review", headers=headers, json={"decision": decision},
        )

    assert review("fixture-sql", "later").status_code == 422
    assert review("missing", "accepted").status_code == 404
    accepted = review("fixture-sql", "accepted")
    assert accepted.status_code == 200
    assert accepted.json()["reviewed_at"]
    assert review("fixture-sql", "accepted").json() == accepted.json()
    assert review("fixture-sql", "rejected").status_code == 409
    assert review("fixture-git", "rejected").status_code == 200
    with Session(engine) as db:
        seed(db)

    pending = client.get(pending_path, headers=headers).json()
    assert [item["source_id"] for item in pending] == ["fixture-python"]
    skills = client.get(skills_path, headers=headers).json()
    assert len(skills) == 1
    assert skills[0]["name"] == "SQL"
    assert skills[0]["evidence"][0]["source_type"] == "fixture"
    assert skills[0]["evidence"][0]["source_title"] == "Sample library report"


def test_github_refresh_and_role_gaps(workspace, monkeypatch):
    from backend.github_import import RepositoryMetadata

    client, headers, engine = workspace
    monkeypatch.setenv("SELFSTUDY_GITHUB_REPOSITORY", "example/portfolio")
    monkeypatch.delenv("SELFSTUDY_GITHUB_TOKEN", raising=False)
    repo = RepositoryMetadata(id=42, full_name="example/portfolio")
    languages = {"Python": 100, "Java": 50, "HTML": 30}
    monkeypatch.setattr("backend.main.fetch_repository", lambda name, token: (repo, languages))
    refresh = "/api/v1/github/refresh"
    assert client.post(refresh).status_code == 401
    assert client.post(refresh, headers=headers).json() == {"repository": repo.full_name, "created": 2}
    queue = client.get("/api/v1/evidence/pending", headers=headers).json()
    python = next(item for item in queue if item["source_id"] == "github:42:python")
    java = next(item for item in queue if item["source_id"] == "github:42:java")
    assert python["source_url"] == "https://github.com/example/portfolio"
    assert python["source_type"] == "github"
    assert python["observed_at"]

    for item, decision in [(python, "accepted"), (java, "rejected")]:
        response = client.put(
            f"/api/v1/evidence/{item['source_id']}/review", headers=headers, json={"decision": decision},
        )
        assert response.status_code == 200

    languages["Python"] = 150
    assert client.post(refresh, headers=headers).json()["created"] == 0
    with Session(engine) as db:
        from backend.models import Evidence

        assert db.get_one(Evidence, "github:42:java").review_status == "rejected"
    gaps = {gap["role"]: gap for gap in client.get("/api/v1/gaps", headers=headers).json()}
    ml = gaps["AI/ML Engineer"]
    software = gaps["Software Developer"]
    assert ml["status"] == "assessment_needed"
    assert ml["evidence"][0]["review_status"] == "accepted"
    for field in ("source_id", "source_url", "source_type", "observed_at", "excerpt"):
        assert ml["evidence"][0][field] == python[field]
    assert software["status"] == "evidence_needed"
    assert software["evidence"] == []
    assert ml["requirement_source"] != software["requirement_source"]
