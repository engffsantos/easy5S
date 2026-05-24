"""Add corrective action events

Revision ID: b7a9c2d4e6f8
Revises: 4951e8a1ae7e
Create Date: 2026-05-23 23:35:00.000000

"""
from alembic import op
import sqlalchemy as sa


revision = 'b7a9c2d4e6f8'
down_revision = '4951e8a1ae7e'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('corrective_actions') as batch_op:
        batch_op.add_column(sa.Column('question_id', sa.String(), nullable=True))
        batch_op.create_foreign_key(
            'fk_corrective_actions_question_id_questions',
            'questions',
            ['question_id'],
            ['id']
        )

    op.create_table(
        'corrective_action_events',
        sa.Column('id', sa.String(), nullable=False),
        sa.Column('action_id', sa.String(), nullable=False),
        sa.Column('user_id', sa.String(), nullable=True),
        sa.Column('event_type', sa.String(), nullable=False),
        sa.Column('from_status', sa.String(), nullable=True),
        sa.Column('to_status', sa.String(), nullable=True),
        sa.Column('observation', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.func.now(), nullable=False),
        sa.ForeignKeyConstraint(['action_id'], ['corrective_actions.id']),
        sa.ForeignKeyConstraint(['user_id'], ['users.id']),
        sa.PrimaryKeyConstraint('id')
    )


def downgrade():
    op.drop_table('corrective_action_events')

    with op.batch_alter_table('corrective_actions') as batch_op:
        batch_op.drop_constraint('fk_corrective_actions_question_id_questions', type_='foreignkey')
        batch_op.drop_column('question_id')
