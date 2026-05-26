"""fix_role_constraint_and_text_fields

Revision ID: 247e251dfa3f
Revises: 8a2c3d4e5f6b
Create Date: 2026-05-26 07:09:05.498093

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '247e251dfa3f'
down_revision: Union[str, None] = '8a2c3d4e5f6b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("ALTER TABLE users DROP CONSTRAINT IF EXISTS users_role_check")
    op.execute("ALTER TABLE users ADD CONSTRAINT users_role_check CHECK (role IN ('AGENT', 'SUPERVISOR', 'COMPLIANCE'))")
    op.alter_column('complaints', 'escalation_reason', type_=sa.Text(), existing_type=sa.String(255))


def downgrade() -> None:
    op.execute("ALTER TABLE users DROP CONSTRAINT IF EXISTS users_role_check")
    op.execute("ALTER TABLE users ADD CONSTRAINT users_role_check CHECK (role IN ('AGENT', 'SUPERVISOR'))")
    op.alter_column('complaints', 'escalation_reason', type_=sa.String(255), existing_type=sa.Text())
