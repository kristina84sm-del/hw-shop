import pytest

from shop import Cart, FixedCoupon, PercentageCoupon


def test_percent_discount(cart):
    assert PercentageCoupon(10)(cart) == 773.77


def test_percent_zero_ok(cart):
    assert PercentageCoupon(0)(cart) == cart.total


@pytest.mark.parametrize(
    "percent",
    [-5, 101, 150],
    ids=["neg", "101", "150"],
)
def test_percent_out_of_range(percent):
    with pytest.raises(ValueError, match="процент"):
        PercentageCoupon(percent)


def test_percent_eq(cart):
    assert PercentageCoupon(10) == PercentageCoupon(10)
    assert PercentageCoupon(10) != PercentageCoupon(20)
    assert (PercentageCoupon(10) == cart) is False


def test_percent_repr():
    assert repr(PercentageCoupon(10)) == "PercentageCoupon(10%)"


def test_fixed_discount(cart):
    assert FixedCoupon(50)(cart) == 809.75


def test_fixed_floor(cart):
    assert FixedCoupon(10_000)(cart) == 0.0


def test_fixed_validation():
    with pytest.raises(ValueError, match="сумма"):
        FixedCoupon(-1)
    assert repr(FixedCoupon(50)) == "FixedCoupon(50₽)"