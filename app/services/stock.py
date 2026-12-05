from sqlalchemy.orm import Session
from app.models import Product, StockMovement


ALLOWED_TYPES = {"sale", "delivery", "adjustment"}
ALLOWED_SOURCES = {"panel", "csv", "scanner", "sim"}



class StockError(Exception):
    pass


def record_movement(
        session:Session,
        product_id: int,
        quantity: int,
        movement_type: str,
        source: str,
) -> StockMovement:
    if movement_type not in ALLOWED_TYPES:
        raise StockError(f"Nieznany typ ruchu: {movement_type}")
    if source not in ALLOWED_SOURCES:
        raise StockError(f"Nieznane źródło: {source}")

    if quantity == 0:
            raise StockError("Ruch musi się zmienić przynajmniej o jedną sztukę.")

    product = session.get(Product, product_id)
    if product is None:
        raise StockError(f"Nie ma produktu o podanym id {product_id}")

    if movement_type == "sale" and quantity > 0:
        raise StockError("Sprzedaż musi mieć ujemną ilość (towar wychodzi)")
    if movement_type == "delivery" and quantity < 0:
        raise StockError("Dostawa musi mieć dodatnią ilość (towar przychodzi)")

    new_stock = product.stock + quantity
    if movement_type == "adjustment" and new_stock < 0:
        raise StockError(
            f"Korekta dałaby ujemny stan ({new_stock}). "
            f"Stan fizyczny nie może być ujemny, sprawdź wpisaną ilość."
        )

    
    
    movement = StockMovement(
        product_id = product_id,
        quantity = quantity,
        movement_type = movement_type,
        source = source,
    )

    session.add(movement)
    product.stock = new_stock
    session.commit()
    return movement