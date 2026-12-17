from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import ORDER_APPROVED, PurchaseOrderLine, PurchaseOrder


def in_transit_quantity(session: Session, product_id: int) -> int:
    query = (
        select(func.coalesce(func.sum(PurchaseOrderLine.quantity), 0))
        .select_from(PurchaseOrderLine)
        .join(PurchaseOrderLine.order)
        .where(PurchaseOrderLine.product_id == product_id)
        .where(PurchaseOrder.status == ORDER_APPROVED)
    )
    return session.scalar(query)