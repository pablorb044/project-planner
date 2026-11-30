"""refine decision and message relationships

Revision ID: ad1a6452f0c1
Revises: 7413fbe06e4c
Create Date: 2026-11-30 15:40:06.952360

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ad1a6452f0c1'
down_revision: Union[str, Sequence[str], None] = '7413fbe06e4c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_unique_constraint(
        'uq_project_sections_id_project',
        'project_sections',
        ['id', 'project_id'],
    )

    op.drop_constraint(
        op.f('fk_messages_section_id_project_sections'),
        'messages',
        type_='foreignkey',
    )

    op.create_foreign_key(
        'fk_messages_section_project',
        'messages',
        'project_sections',
        ['section_id', 'project_id'],
        ['id', 'project_id'],
        ondelete='CASCADE',
    )

    op.add_column(
        'project_decisions',
        sa.Column('section_id', sa.Uuid(), nullable=False),
    )

    op.add_column(
        'project_decisions',
        sa.Column(
            'status',
            sa.String(length=20),
            server_default=sa.text("'active'"),
            nullable=False,
        ),
    )

    op.create_check_constraint(
        'ck_project_decisions_status',
        'project_decisions',
        "status IN ('active', 'replaced')",
    )

    op.create_index(
        'ix_project_decisions_section_created',
        'project_decisions',
        ['section_id', 'created_at'],
        unique=False,
    )

    op.create_foreign_key(
        'fk_project_decisions_section_project',
        'project_decisions',
        'project_sections',
        ['section_id', 'project_id'],
        ['id', 'project_id'],
        ondelete='CASCADE',
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint(
        'fk_project_decisions_section_project',
        'project_decisions',
        type_='foreignkey',
    )

    op.drop_constraint(
        'fk_messages_section_project',
        'messages',
        type_='foreignkey',
    )

    op.drop_constraint(
        'ck_project_decisions_status',
        'project_decisions',
        type_='check',
    )

    op.drop_index(
        'ix_project_decisions_section_created',
        table_name='project_decisions',
    )

    op.drop_column('project_decisions', 'status')
    op.drop_column('project_decisions', 'section_id')

    op.drop_constraint(
        'uq_project_sections_id_project',
        'project_sections',
        type_='unique',
    )

    op.create_foreign_key(
        op.f('fk_messages_section_id_project_sections'),
        'messages',
        'project_sections',
        ['section_id'],
        ['id'],
        ondelete='CASCADE',
    )