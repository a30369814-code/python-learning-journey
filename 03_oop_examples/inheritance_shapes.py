from abc import ABC, abstractmethod
import math


class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        raise NotImplementedError


class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius**2


class Square(Shape):
    def __init__(self, side: float):
        self.side = side

    def area(self) -> float:
        return self.side**2


class Triangle(Shape):
    def __init__(self, base: float, height: float):
        self.base = base
        self.height = height

    def area(self) -> float:
        return self.base * self.height / 2


class Pizza(Circle):
    def __init__(self, topping: str, radius: float):
        super().__init__(radius)
        self.topping = topping


if __name__ == "__main__":
    shapes = [Circle(4), Square(5), Triangle(6, 7), Pizza("pepperoni", 15)]
    for shape in shapes:
        print(f"{type(shape).__name__}: {shape.area():.2f} cm²")
