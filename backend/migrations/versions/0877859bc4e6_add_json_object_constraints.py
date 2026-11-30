"""add JSON object constraints

Revision ID: 0877859bc4e6
Revises: ad1a6452f0c1
Create Date: 2026-11-30 17:25:01.690581

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0877859bc4e6'
down_revision: Union[str, Sequence[str], None] = 'ad1a6452f0c1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_check_constraint(
        "ck_project_sections_content_object",
        "project_sections",
        "jsonb_typeof(content) = 'object'",
    )
    op.create_check_constraint(
        "ck_change_proposals_content_object",
        "change_proposals",
        "jsonb_typeof(content) = 'object'",
    )


def downgrade() -> None:
    op.drop_constraint(
        "ck_change_proposals_content_object",
        "change_proposals",
        type_="check",
    )
    op.drop_constraint(
        "ck_project_sections_content_object",
        "project_sections",
        type_="check",
    )