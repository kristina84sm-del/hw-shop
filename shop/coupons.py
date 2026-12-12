from shop.cart import Cart


class PercentageCoupon:
    def __init__(self, percent: float) -> None:
        if not (0 <= percent <= 100):
            raise ValueError("процент должен быть от 0 до 100")
        self.percent = percent

    def __call__(self, cart: Cart) -> float:
        return round(cart.total * (1 - self.percent / 100), 2)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, PercentageCoupon):
            return NotImplemented
        return self.percent == other.percent

    def __repr__(self) -> str:
        return f"PercentageCoupon({int(self.percent)}%)"


class FixedCoupon:
    def __init__(self, amount: float) -> None:
        if amount < 0:
            raise ValueError("сумма должна быть >= 0")
        self.amount = float(amount)

    def __call__(self, cart: Cart) -> float:
        return round(max(0.0, cart.total - self.amount), 2)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, FixedCoupon):
            return NotImplemented
        return self.amount == other.amount

    def __repr__(self) -> str:
        amount_str = int(self.amount) if self.amount.is_integer() else self.amount
        return f"FixedCoupon({amount_str}₽)"
