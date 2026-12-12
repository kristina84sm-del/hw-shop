import pytest

from shop import Cart, Product


@pytest.fixture
def cart() -> Cart:
    c = Cart()
    c += Product("чай", 149.5, 2)
    c += Product("сыр", 320.0, 1)
    c += Product("кофе", 80.25, 3)
    return c
