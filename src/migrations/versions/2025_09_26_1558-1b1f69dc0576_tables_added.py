"""tables added

Revision ID: 1b1f69dc0576
Revises: 0286677aaa7c
Create Date: 2025-09-26 15:58:04.237011

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "1b1f69dc0576"
down_revision: Union[str, Sequence[str], None] = "0286677aaa7c"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "private",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("text", sa.String(length=600), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_table(
        "protected",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("text", sa.String(length=600), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("email", sa.String(length=200), nullable=False),
        sa.Column("hashed_password", sa.String(length=200), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("email"),
    )


def downgrade() -> None:
    op.drop_table("users")
    op.drop_table("protected")
    op.drop_table("private")
