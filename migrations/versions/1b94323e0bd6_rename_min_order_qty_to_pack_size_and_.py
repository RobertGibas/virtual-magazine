"""rename min_order_qty to pack_size and add check

Revision ID: 1b94323e0bd6
Revises: 7ff609ce9536
Create Date: 2026-12-04 20:48:41.307814

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1b94323e0bd6'
down_revision: Union[str, Sequence[str], None] = '7ff609ce9536'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table("products") as batch_op:
        batch_op.alter_column("min_order_qty", new_column_name="pack_size")
        batch_op.create_check_constraint(
            "ck_products_pack_size_positive", "pack_size >= 1"
        )

def downgrade() -> None:
    with op.batch_alter_table("products") as batch_op:
        batch_op.drop_constraint("ck_products_pack_size_positive", type_="check")
        batch_op.alter_column("pack_size", new_column_name="min_order_qty")
