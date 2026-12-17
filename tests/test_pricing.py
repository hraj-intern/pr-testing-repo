import pytest

from inventory.pricing import bulk_discount, order_total


@pytest.mark.parametrize("qty,rate", [(0, 0.0), (9, 0.0), (10, 0.05), (50, 0.10), (99, 0.10), (100, 0.15)])
def test_bulk_discount_tiers(qty, rate):
    assert bulk_discount(qty) == rate


def test_order_total_applies_discount_then_tax():
    assert order_total(2.0, 10) == 19.0
    assert order_total(2.0, 10, tax_rate=0.1) == 20.9


INVALID = [{"unit_price": -1, "quantity": 1}, {"unit_price": 1, "quantity": 1, "tax_rate": 1.0}]


@pytest.mark.parametrize("kwargs", INVALID)
def test_order_total_validates(kwargs):
    with pytest.raises(ValueError):
        order_total(**kwargs)


def test_bulk_discount_rejects_negative():
    with pytest.raises(ValueError):
        bulk_discount(-1)
