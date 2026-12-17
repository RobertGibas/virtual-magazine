from app.models import Product, PurchaseOrder, PurchaseOrderLine, Supplier


def make_supplier(session, name="Dostawca testowy"):
    supplier = Supplier(name=name)
    session.add(supplier)
    session.flush()
    return supplier

def make_product(
        session,
        supplier=None,
        sku="TEST-1",
        stock=0,
        capacity=40,
        reorder_point=10,
        pack_size=1,
):
    if supplier is None:
        supplier = make_supplier(session)

    product = Product(
        sku=sku,
        name=f"Procuct {sku}",
        capacity=capacity,
        reorder_point=reorder_point,
        stock=stock,
        pack_size=pack_size,
        supplier_id=supplier.id,
    )
    session.add(product)
    session.commit()
    return product


def make_order(session, supplier, status, lines):
    order = PurchaseOrder(supplier_id=supplier.id, status=status)
    for product, quantity in lines:
        order.lines.append(
            PurchaseOrderLine(
                product_id=product.id,
                first_proposed_qty=quantity,
                quantity=quantity,
            )
        )
    session.add(order)
    session.commit()
    return order