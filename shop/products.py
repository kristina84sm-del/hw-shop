from dataclasses import dataclass


@dataclass
class Product:
    name: str
    price: float
    quantity: int = 1

    def __post_init__(self) -> None:
        if self.price < 0 or self.quantity < 0:
            raise ValueError("price и quantity не могут быть отрицательными")

    @property
    def total(self) -> float:
        return self.price * self.quantity
