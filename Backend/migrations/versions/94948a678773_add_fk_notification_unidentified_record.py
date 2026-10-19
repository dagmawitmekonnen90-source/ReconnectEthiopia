"""add_fk_notification_unidentified_record

Revision ID: 94948a678773
Revises: 52720ba85f47
Create Date: 2026-10-16 11:49:26.290605

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '94948a678773'
down_revision = '52720ba85f47'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('notifications', schema=None) as batch_op:
        batch_op.create_foreign_key(
            'fk_notifications_unidentified_record_id',
            'unidentified_records',
            ['unidentified_record_id'],
            ['id']
        )


def downgrade():
    with op.batch_alter_table('notifications', schema=None) as batch_op:
        batch_op.drop_constraint('fk_notifications_unidentified_record_id', type_='foreignkey')
