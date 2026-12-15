"""Persist source type and URL for imported evidence."""
from alembic import op
import sqlalchemy as sa

revision = "0002"
down_revision = "0001"


def upgrade():
    op.add_column("evidence", sa.Column("source_type", sa.String(20), nullable=False, server_default="fixture"))
    op.add_column("evidence", sa.Column("source_url", sa.String(255), nullable=True))


def downgrade():
    op.drop_column("evidence", "source_url")
    op.drop_column("evidence", "source_type")
