"""Create the owner profile and evidence review tables."""
from alembic import op
import sqlalchemy as sa

revision = "0001"
down_revision = None


def upgrade():
    profiles = op.create_table(
        "profiles",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(120), nullable=False),
        sa.Column("institution", sa.String(160), nullable=False),
        sa.Column("degree", sa.String(100), nullable=False),
        sa.Column("goals", sa.Text(), nullable=False),
        sa.CheckConstraint("id = 1", name="single_owner"),
    )
    op.bulk_insert(profiles, [{"id": 1, "name": "", "institution": "", "degree": "", "goals": ""}])
    op.create_table(
        "skills",
        sa.Column("slug", sa.String(60), primary_key=True),
        sa.Column("name", sa.String(120), nullable=False),
    )
    op.create_table(
        "evidence",
        sa.Column("source_id", sa.String(100), primary_key=True),
        sa.Column("skill_slug", sa.String(60), sa.ForeignKey("skills.slug"), nullable=False),
        sa.Column("source_title", sa.String(160), nullable=False),
        sa.Column("excerpt", sa.Text(), nullable=False),
        sa.Column("category", sa.String(30), nullable=False),
        sa.Column("observed_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("review_status", sa.String(20), nullable=False),
        sa.Column("reviewed_at", sa.DateTime(timezone=True)),
        sa.CheckConstraint("review_status in ('pending', 'accepted', 'rejected')", name="valid_review_status"),
    )


def downgrade():
    op.drop_table("evidence")
    op.drop_table("skills")
    op.drop_table("profiles")
