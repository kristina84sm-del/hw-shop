from shop import Cart, Product


def test_cart_starts_empty():
    cart = Cart()
    assert len(cart) == 0
    assert bool(cart) is False


def test_cart_iadd_and_len():
    cart = Cart()
    cart += Product("чай", 149.5, 2)
    cart += Product("сыр", 320.0, 3)
    assert len(cart) == 2


def test_cart_getitem():
    cart = Cart()
    cart += Product("чай", 149.5, 2)
    cart += Product("сыр", 320.0, 1)
    assert cart[0].name == "чай"


def test_cart_contains(cart):
    assert ("чай" in cart) is True
    assert ("хлеб" in cart) is False


def test_cart_bool_after_add():
    cart = Cart()
    cart += Product("чай", 149.5, 1)
    assert bool(cart) is True


def test_cart_iter_order(cart):
    assert [p.name for p in cart] == ["чай", "сыр", "кофе"]


def test_cart_total(cart):
    assert cart.total == 859.75


class TestCartContains:
    def test_item_present(self, cart):
        assert "чай" in cart

    def test_item_absent(self, cart):
        assert "хлеб" not in cart

    def test_exact_name_match(self, cart):
        assert ("Чай" in cart) is False
