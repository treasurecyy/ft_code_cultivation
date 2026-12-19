class Plant:
    def __init__(self, name: str, height: float,
                 age_in_days: int, growth_rate: float = 0.0) -> None:
        self.name = name
        self._height = 0.0
        self._age_in_days = 0
        self.growth_rate = growth_rate
        self.set_height(height)
        self.set_age_in_days(age_in_days)
        self._stats = self.Stats()

    def grow(self) -> None:
        self._height = round(self._height + self.growth_rate, 1)
        self._stats.increment_grow()

    def age(self) -> None:
        self._age_in_days += 1
        self._stats.increment_age()

    def show(self) -> None:
        print(f"{self.name}: "
              f"{self._height}cm, "
              f"{self._age_in_days} days old")
        self._stats.increment_show()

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

    @staticmethod
    def is_old(age: int) -> bool:
        return age > 365

    @classmethod
    def create_anonymous(cls) -> Plant:
        return cls("Unknown plant", 0.0, 0, 0.0)

    class Stats:
        def __init__(self) -> None:
            self._grow_count = 0
            self._age_count = 0
            self._show_count = 0
            self._shade_count = 0

        def increment_grow(self) -> None:
            self._grow_count += 1

        def increment_age(self) -> None:
            self._age_count += 1

        def increment_show(self) -> None:
            self._show_count += 1

        def increment_shade(self) -> None:
            self._shade_count += 1

        def display(self) -> None:
            print(f"Stats: {self._grow_count} grow, "
                  f"{self._age_count} age, "
                  f"{self._show_count} show")

        def display_tree_stats(self) -> None:
            self.display()
            print(f"{self._shade_count} shade")

    def display_stats(self) -> None:
        self._stats.display()


def display_stats(plant: Plant) -> None:
    plant.display_stats()


class Flower(Plant):
    def __init__(self, name: str, height: float, age_in_days: int,
                 growth_rate: float, color: str) -> None:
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
            print(f"{self.name.capitalize()} has not bloomed yet")
        else:
            print(f"{self.name.capitalize()} is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name: str, height: float, age_in_days: int,
                 growth_rate: float, trunk_diameter: float = 0.0) -> None:
        super().__init__(name, height, age_in_days, growth_rate)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        self._stats.increment_shade()
        print(f"Tree {self.name} "
              f"now produces a shade of "
              f"{self._height:.1f}cm long and "
              f"{self.trunk_diameter:.1f}cm wide.")

    def grow(self) -> None:
        super().grow()

    def age(self) -> None:
        super().age()

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")

    def display_stats(self) -> None:
        self._stats.display_tree_stats()


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age_in_days: int,
                 growth_rate: float, harvest_season: str) -> None:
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


class Seed(Flower):
    def __init__(self, name: str, height: float, age_in_days: int,
                 growth_rate: float, color: str) -> None:
        super().__init__(name, height, age_in_days, growth_rate, color)
        self.seeds = 0

    def bloom(self) -> None:
        super().bloom()
        self.seeds = 42

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seeds}")


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_old(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_old(400)}")
    print()
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, 8.0, "red")
    rose.show()
    print("[statistics for Rose]")
    display_stats(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    print("[statistics for Rose]")
    display_stats(rose)
    print()
    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 0, 5.0)
    oak.show()
    print("[statistics for Oak]")
    display_stats(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("[statistics for Oak]")
    display_stats(oak)
    print()
    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, 1.5, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.bloom()
    for i in range(1, 21):
        sunflower.grow()
        sunflower.age()
    sunflower.show()
    print("[statistics for Sunflower]")
    display_stats(sunflower)
    print()
    print("=== Anonymous")
    anonymous = Plant.create_anonymous()
    anonymous.show()
    print("[statistics for Unknown plant]")
    display_stats(anonymous)
