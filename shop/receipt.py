from shop.cart import Cart
from shop.coupons import PercentageCoupon


class Receipt:
    def __init__(self, cart: Cart, coupon: PercentageCoupon | None = None) -> None:
        self.cart = cart
        self.coupon = coupon

    def __len__(self) -> int:
        return len(self.cart)

    def __str__(self) -> str:
        lines = [f"{'Товар':<12}{'Кол-во':>6}{'Сумма':>12}"]
        for p in self.cart:
            lines.append(f"{p.name:<12}{p.quantity:>6}{p.total:>12.2f}")
        lines.append("─" * 30)
        lines.append(f"{'Итого:':<18}{self.cart.total:>12.2f}")
        if self.coupon is not None:
            to_pay = self.coupon(self.cart)
            discount = self.cart.total - to_pay
            lines.append(
                f"{f'Скидка {int(self.coupon.percent)}%:':<18}{-discount:>12.2f}"
            )
            lines.append(f"{'К оплате:':<18}{to_pay:>12.2f}")
        return "\n".join(lines)
