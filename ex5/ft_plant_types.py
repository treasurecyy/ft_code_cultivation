class Plant:
    def __init__(self, name: str, height: float,
                 age_in_days: int, growth_rate: float) -> None:
        self.name = name
        self._height = 0.0
        self._age_in_days = 0
        self.growth_rate = growth_rate
        self.set_height(height)
        self.set_age_in_days(age_in_days)

    def grow(self) -> None:
        self._height = round(self._height + self.growth_rate, 1)

    def age(self) -> None:
        self._age_in_days += 1

    def show(self) -> None:
        print(f"{self.name}: "
              f"{self._height}cm, "
              f"{self._age_in_days} days old")

    def set_height(self, height: float) -> None:
        if height >= 0:
            self._height = round(height, 1)
        else:
            print(f"{self.name.capitalize()}: Error, height can't be negative")
            print("Height update rejected")

    def set_age_in_days(self, age_in_days: int) -> None:
        if age_in_days >= 0:
            self._age_in_days = age_in_days
        else:
            print(f"{self.name.capitalize()}: Error, age can't be negative")
            print("age update rejected")

    def get_height(self) -> float:
        return self._height

    def get_age_in_days(self) -> int:
        return self._age_in_days


class Flower(Plant):
    def __init__(self, name: str, height: float,
                 age_in_days: int, growth_rate: float, color: str):
        super().__init__(name, height, age_in_days, growth_rate)
        self.color = color
        self.bloomed = False

    def bloom(self) -> None:
        self.bloomed = True

    def grow(self) -> None:
        super().grow()

    def age(self) -> None:
        super().age()

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if not self.bloomed:
            print(f"{self.name} has not bloomed yet")
        else:
            print(f"{self.name} is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name: str, height: float,
                 age_in_days: int, growth_rate: float, trunk_diameter: float):
        super().__init__(name, height, age_in_days, growth_rate)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(f"Tree {self.name.capitalize()} now produces a shade of "
              f"{self._height:.1f}cm long and "
              f"{self.trunk_diameter:.1f}cm wide.")

    def grow(self) -> None:
        super().grow()

    def age(self) -> None:
        super().age()

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age_in_days: int,
                 growth_rate: float, harvest_season: str):
        super().__init__(name, height, age_in_days, growth_rate)
        self.harvest_season = harvest_season
        self.nutritional_value = 0

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")

    def grow(self) -> None:
        super().grow()
        self.nutritional_value += 1

    def age(self) -> None:
        super().age()
        self.nutritional_value += 1


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, 0, "red")
    rose.show()
    rose.bloom()
    print("[asking the rose to bloom]")
    rose.show()
    print()
    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 0, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print()
    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, 2.1, "April")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for i in range(1, 21):
        tomato.grow()
        tomato.age()
    tomato.show()
