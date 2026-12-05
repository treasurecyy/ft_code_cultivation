class Plant:
    def __init__(self, name: str, height: float, age_in_days: int,
                 growth_rate: float) -> None:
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
        print(f"Created: {self.name}: "
              f"{self._height}cm, "
              f"{self._age_in_days} days old")

    def set_height(self, height: float) -> None:
        if height >= 0:
            self._height = round(height, 1)
        else:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")

    def set_age_in_days(self, age_in_days: int) -> None:
        if age_in_days >= 0:
            self._age_in_days = age_in_days
        else:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")

    def get_height(self) -> float:
        return self._height

    def get_age_in_days(self) -> int:
        return self._age_in_days


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10, 0.8)
    print("Plant created: ", end="")
    rose.show()
    print()
    rose.set_height(25)
    rose.set_age_in_days(30)
    print(f"Height updated: {rose.get_height()}cm")
    print(f"Age updated: {rose.get_age_in_days()} days")
    print()
    rose.set_height(-1)
    rose.set_age_in_days(-1)
    print()
    print("Current state: ", end="")
    rose.show()
