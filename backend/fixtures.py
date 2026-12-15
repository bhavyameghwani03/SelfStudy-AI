"""Opt-in synthetic evidence for local development."""
from datetime import datetime, timezone

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from backend.config import database_url
from backend.models import Evidence, Skill

FIXTURES = (
    ("fixture-python", "python", "Python", "Sample weather notebook", "The notebook uses Python to clean sample weather records."),
    ("fixture-sql", "sql", "SQL", "Sample library report", "The report includes a SQL query joining books and loans."),
    ("fixture-git", "git", "Git", "Sample project README", "The README describes a Git branching workflow."),
)


def seed(db: Session) -> None:
    for source_id, slug, name, title, excerpt in FIXTURES:
        if db.get(Skill, slug) is None:
            db.add(Skill(slug=slug, name=name))
            db.flush()
        if db.get(Evidence, source_id) is None:
            db.add(Evidence(
                source_id=source_id, skill_slug=slug, source_title=title, excerpt=excerpt,
                category="claimed", observed_at=datetime(2026, 1, 1, tzinfo=timezone.utc),
            ))
    db.commit()


if __name__ == "__main__":
    with Session(create_engine(database_url())) as session:
        seed(session)
