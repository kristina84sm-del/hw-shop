from shop import Cart, PercentageCoupon, Product, Receipt

cart = Cart()
cart += Product("молоко", 89.0, 4)
cart += Product("хлеб", 45.0, 2)
cart += Product("шоколад", 120.0, 1)
print(Receipt(cart, PercentageCoupon(15)))
