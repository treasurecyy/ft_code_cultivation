class Plant:
    def __init__(self, name: str, height: float,
                 age_in_days: int, growth_rate: float = 0.0) -> None:
        self.name = name
        self.height = round(height, 1)
        self.age_in_days = age_in_days
        self.growth_rate = growth_rate

    def grow(self) -> None:
        self.height = round(self.height + self.growth_rate, 1)

    def age(self) -> None:
        self.age_in_days += 1

    def show(self) -> None:
        print(f"Created: {self.name}: "
              f"{self.height}cm, "
              f"{self.age_in_days} days old")


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    rose = Plant("Rose", 25.0, 30, 0.2)
    oak = Plant("Oak", 200.0, 365, 0.5)
    cactus = Plant("Cactus", 5.0, 90, 0.3)
    sunflower = Plant("Sunflower", 80.0, 45, 0.6)
    fern = Plant("Fern", 15.0, 120, 0.7)
    rose.show()
    oak.show()
    cactus.show()
    sunflower.show()
    fern.show()
