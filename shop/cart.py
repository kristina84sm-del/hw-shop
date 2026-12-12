from typing import Self

from shop.products import Product


class Cart:
    def __init__(self) -> None:
        self._products: list[Product] = []

    def __iadd__(self, product: Product) -> Self:
        self._products.append(product)
        return self

    def __len__(self) -> int:
        return len(self._products)

    def __getitem__(self, index: int) -> Product:
        return self._products[index]

    def __contains__(self, name: str) -> bool:
        return any(p.name == name for p in self._products)

    def __bool__(self) -> bool:
        return bool(self._products)

    def __iter__(self):
        return iter(self._products)

    @property
    def total(self) -> float:
        return sum(p.total for p in self._products)
