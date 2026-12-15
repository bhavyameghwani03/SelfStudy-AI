from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Profile(Base):
    __tablename__ = "profiles"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), default="")
    institution: Mapped[str] = mapped_column(String(160), default="")
    degree: Mapped[str] = mapped_column(String(100), default="")
    goals: Mapped[str] = mapped_column(Text, default="")

    __table_args__ = (CheckConstraint("id = 1", name="single_owner"),)


class Skill(Base):
    __tablename__ = "skills"

    slug: Mapped[str] = mapped_column(String(60), primary_key=True)
    name: Mapped[str] = mapped_column(String(120))


class Evidence(Base):
    __tablename__ = "evidence"

    source_id: Mapped[str] = mapped_column(String(100), primary_key=True)
    skill_slug: Mapped[str] = mapped_column(ForeignKey("skills.slug"))
    source_title: Mapped[str] = mapped_column(String(160))
    source_type: Mapped[str] = mapped_column(String(20), server_default="fixture")
    source_url: Mapped[str | None] = mapped_column(String(255))
    excerpt: Mapped[str] = mapped_column(Text)
    category: Mapped[str] = mapped_column(String(30))
    observed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    review_status: Mapped[str] = mapped_column(String(20), default="pending")
    reviewed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    __table_args__ = (
        CheckConstraint(
            "review_status in ('pending', 'accepted', 'rejected')",
            name="valid_review_status",
        ),
    )
