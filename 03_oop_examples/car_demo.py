from car import Car


def main() -> None:
    cars = [
        Car("Ford", "Mustang", 2024, "red", False),
        Car("Chevrolet", "Corvette", 2025, "black", True),
    ]
    for car in cars:
        print(car.describe())


if __name__ == "__main__":
    main()
