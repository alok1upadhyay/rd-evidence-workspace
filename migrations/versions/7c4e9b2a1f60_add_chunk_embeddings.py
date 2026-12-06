"""add 384-dimensional chunk embeddings

Revision ID: 7c4e9b2a1f60
Revises: 5615d463dfa7
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from pgvector.sqlalchemy import Vector


revision: str = "7c4e9b2a1f60"
down_revision: Union[str, Sequence[str], None] = "5615d463dfa7"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "document_chunks",
        sa.Column(
            "embedding",
            Vector(384),
            nullable=True,
        ),
    )


def downgrade() -> None:
    op.drop_column("document_chunks", "embedding")
