import math


def calculate_order_quantity(
        stock:int,
        in_transit:int,
        capacity:int,
        reorder_point:int,
        pack_size:int,
) -> int:
    if pack_size <= 0:
        raise ValueError(f"Wielkość opakowania musi wynosić co najmniej 1, a jest {pack_size}")
    available = max(stock, 0) + in_transit
    
    if available > reorder_point:
        return 0

    to_order = capacity - available

    packs = math.ceil(to_order / pack_size)
    return packs * pack_size