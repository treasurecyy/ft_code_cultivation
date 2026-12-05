class Plant:
    def __init__(self, name: str, height: float,
                 age_in_days: int, growth_rate: float) -> None:
        self.name = name
        self.height = height
        self.age_in_days = age_in_days
        self.growth_rate = growth_rate

    def show(self) -> None:
        print(f"{self.name}:"
              f"{self.height}cm, "
              f"{self.age_in_days} days old")

    def grow(self) -> None:
        self.height = round(self.height + self.growth_rate, 1)

    def age(self) -> None:
        self.age_in_days += 1


if __name__ == "__main__":
    rose = Plant("Rose", 25.0, 30, 0.8)
    print("=== Garden Plant Growth ===")
    rose.show()
    initial_height = rose.height
    for i in range(1, 8):
        print("=== Day", i, "===")
        rose.grow()
        rose.age()
        rose.show()
    growth_this_week = round(rose.height - initial_height, 1)
    print("Growth this week:", f"{growth_this_week}cm")
