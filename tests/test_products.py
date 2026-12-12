import pytest

from shop.products import Product


@pytest.mark.parametrize(
    "name, price, quantity, total",
    [
        ("чай", 149.5, 2, 299.0),
        ("сыр", 320.0, 1, 320.0),
        ("кофе", 80.25, 3, 240.75),
    ],
    ids=["two-items", "default-qty", "three-items"],
)
def test_product_total(name, price, quantity, total):
    assert Product(name, price, quantity).total == total


@pytest.mark.parametrize(
    "name, price, quantity",
    [
        ("брак", -10, 1),
        ("брак", 10, -1),
    ],
    ids=["negative-price", "negative-qty"],
)
def test_product_rejects_negative(name, price, quantity):
    with pytest.raises(ValueError, match="отрицательн"):
        Product(name, price, quantity)
