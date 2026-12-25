"""merge migrations

Revision ID: edb3b5ca3796
Revises: 56822ad3fdc1
Create Date: 2026-12-25 07:58:05.023713

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'edb3b5ca3796'
down_revision: Union[str, Sequence[str], None] = '56822ad3fdc1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
