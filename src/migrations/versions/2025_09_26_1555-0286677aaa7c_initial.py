"""initial

Revision ID: 0286677aaa7c
Revises:
Create Date: 2025-09-26 15:55:59.372207

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "0286677aaa7c"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
