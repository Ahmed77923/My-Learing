import pytest
from mypackage.pricing import LineItem, PercentageDiscount, FlatDiscount, price_order


@pytest.fixture
def cart():
    return [LineItem("widget", 10.0, 3), LineItem("gadget", 25.0, 1)]


def test_price_order_no_discount(cart):
    assert price_order(cart) == 55.0


@pytest.mark.parametrize(
    "percent,expected",
    [(0, 55.0), (10, 49.5), (50, 27.5), (100, 0.0)],
)
def test_percentage_discount(cart, percent, expected):
    assert price_order(cart, PercentageDiscount(percent)) == expected


def test_flat_discount_cannot_go_negative(cart):
    assert price_order(cart, FlatDiscount(1000)) == 0.0


def test_percentage_discount_rejects_invalid_range():
    with pytest.raises(ValueError):
        PercentageDiscount(150)
