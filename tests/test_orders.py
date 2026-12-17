from sqlalchemy.orm import Session
from tests.factories import make_supplier, make_order, make_product
from app.services.orders import in_transit_quantity
from app.models import ORDER_RECEIVED, ORDER_PROPOSED, ORDER_APPROVED


def test_approved_order_counts_as_in_transit(session):
    supplier = make_supplier(session)
    milk = make_product(session, supplier=supplier, sku="MLEKO")
    make_order(session, supplier, ORDER_APPROVED, [(milk,24)])

    assert in_transit_quantity(session, milk.id) == 24

def test_no_orders_means_nothing_in_transit(session):
    milk = make_product(session, sku="MLEKO")

    assert in_transit_quantity(session,milk.id) == 0

def test_proposed_order_is_not_in_transit(session):
    supplier = make_supplier(session)
    milk = make_product(session, supplier=supplier, sku="MLEKO")
    make_order(session, supplier, ORDER_PROPOSED, [(milk, 24)])

    assert in_transit_quantity(session, milk.id) == 0

def test_received_order_is_not_in_transit(session):
    supplier = make_supplier(session)
    milk = make_product(session, supplier=supplier, sku="MLEKO")
    make_order(session, supplier, ORDER_RECEIVED, [(milk, 24)])

    assert in_transit_quantity(session, milk.id) == 0

def test_two_approved_orders_are_summed(session):
    supplier = make_supplier(session)
    milk = make_product(session, supplier=supplier, sku="MLEKO")
    make_order(session, supplier, ORDER_APPROVED, [(milk, 24)])
    make_order(session, supplier, ORDER_APPROVED, [(milk, 12)])

    assert in_transit_quantity(session, milk.id) == 36

def test_other_products_are_not_counted(session):
    supplier = make_supplier(session)
    milk = make_product(session, supplier=supplier, sku="MLEKO")
    yogurt = make_product(session, supplier=supplier, sku="JOGURT")
    make_order(session, supplier, ORDER_APPROVED, [(milk, 24), (yogurt, 12)])

    assert in_transit_quantity(session, milk.id) == 24