import pytest

from app.models import Product, Supplier
from app.services.stock import StockError, record_movement
from sqlalchemy.exc import IntegrityError


def make_product(session, stock=0, pack_size=1):
    supplier = Supplier(name = "Dostawca testowy")
    session.add(supplier)
    session.flush()

    product = Product(
        sku="TEST-1",
        name="Produkt testowy",
        capacity=40,
        reorder_point=10,
        stock=stock,
        pack_size=pack_size,
        supplier_id=supplier.id,
    )

    session.add(product)
    session.commit()
    return product

def test_delivery_increases_stock(session):
    product = make_product(session)

    record_movement(session, product.id, 24, "delivery", "panel")

    assert product.stock == 24 


def test_sale_can_go_below_zero(session):
    product = make_product(session, stock=3)

    record_movement(session, product.id, -5, "sale", "scanner")

    assert product.stock == -2 


def test_zero_quantity_is_rejected(session):
    product = make_product(session)

    with pytest.raises(StockError, match="Ruch musi się zmienić przynajmniej o jedną sztukę"):
        record_movement(session, product.id, 0, "delivery", "panel")


def test_sale_with_positive_quantity_is_rejected(session):
    product = make_product(session, stock=4)

    with pytest.raises(StockError, match="Sprzedaż musi mieć ujemną ilość"):
        record_movement(session, product.id, 3, "sale", "scanner")

    assert product.stock == 4 

def test_adjustment_below_zero_is_rejected(session):
    product = make_product(session, stock=2)

    with pytest.raises(StockError, match="Korekta dałaby ujemny stan"):
        record_movement(session, product.id, -5, "adjustment", "scanner")

    assert product.stock == 2 

def test_unknown_product_is_rejected(session):
    with pytest.raises(StockError, match="Nie ma produktu"):
        record_movement(session, product_id=999, quantity=1, movement_type="delivery", source="panel")

def test_database_rejects_zero_pack_size(session):
    with pytest.raises(IntegrityError, match="ck_products_pack_size_positive"):
        make_product(session, pack_size=0)