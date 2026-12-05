from sqlalchemy import select
from app.db import SessionLocal
from app.models import Product
from app.services.stock import record_movement

with SessionLocal() as session:
    milk = session.scalars(select(Product).where(Product.sku == "MLEKO-1L")).first()
    if milk is None:
        milk = Product(sku ="MLEKO-1L", name="Mleko-1L", capacity = 40, reorder_point = 10)
        session.add(milk)
        session.commit()
        print("Utworzono produkt o id:", milk.id)

    record_movement(session, milk.id, -50, "sale", "scanner")
    print("Stan po sprzedaży 50 sztuk:", milk.stock)