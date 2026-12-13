from sqlalchemy import select

from app.db import SessionLocal
from app.models import Product, Supplier

with SessionLocal() as session:
    supplier = Supplier(name="Mleczarnia", lead_time_days=2)
    session.add(supplier)
    session.flush()
    print("Dostawca ma id:", supplier.id)

    orphans = session.scalars(select(Product).where(Product.supplier_id.is_(None))).all()
    for product in orphans:
        product.supplier_id = supplier.id
        print("Przypisano dostawce do:", product.name)

    session.commit()