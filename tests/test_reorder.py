import pytest
from app.domain.reorder import calculate_order_quantity



def test_no_order_when_enough_stock():
    result = calculate_order_quantity(
        stock=25, in_transit=0, capacity=40, reorder_point=10, pack_size=1
    )

    assert result == 0

def test_order_is_below_target():
    result = calculate_order_quantity(
        stock=8, in_transit=0, capacity=40, reorder_point=10, pack_size=1
    )

    assert result == 32

def test_no_order_when_delivery_in_transit():
    result = calculate_order_quantity(
        stock=8, in_transit=24, capacity=40, reorder_point=10, pack_size=1
    )

    assert result == 0

def test_order_when_exactly_at_reorder_point():
    result = calculate_order_quantity(
        stock=10, in_transit=0, capacity=40, reorder_point=10, pack_size=1
    )

    assert result == 30


def test_order_rounded_up_to_full_packs():
    result = calculate_order_quantity(
        stock=8, in_transit=0, capacity=40, reorder_point=10, pack_size=12
    )

    assert result == 36

def test_order_exact_full_packs():
    result = calculate_order_quantity(
        stock=4, in_transit=0, capacity=40, reorder_point=10, pack_size=12
    )

    assert result == 36

def test_negative_stock_treated_as_zero():
    result = calculate_order_quantity(
        stock=-2, in_transit=0, capacity=40, reorder_point=10, pack_size=1
    )

    assert result == 40

def test_negative_stock_with_delivery_in_transit():
    result = calculate_order_quantity(
        stock=-5, in_transit=10, capacity=40, reorder_point=10, pack_size=1
    )

    assert result == 30

def test_pack_size_zero_is_rejected():
    with pytest.raises(ValueError, match="co najmniej 1"):
        calculate_order_quantity(
            stock=-2, in_transit=10, capacity=40, reorder_point=10, pack_size=0
        )

def test_pack_size_below_zero():
    with pytest.raises(ValueError, match="co najmniej 1"):
        calculate_order_quantity(
            stock=-2, in_transit=10, capacity=40, reorder_point=10, pack_size=-12
        )