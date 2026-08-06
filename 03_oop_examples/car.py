class Car:
    def __init__(self, brand: str, model: str, year: int, color: str, for_sale: bool):
        self.brand = brand
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale

    def describe(self) -> str:
        status = "for sale" if self.for_sale else "not for sale"
        return f"{self.year} {self.color} {self.brand} {self.model} — {status}"
