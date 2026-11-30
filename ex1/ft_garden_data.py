class	Plant:
	def	__init__(self, name: str, height: int, age_in_days: int) -> None:
		self.name = name
		self.height = height
		self.age_in_days = age_in_days
	
	def	show(self) -> None:
		print(f"{self.name.capitalize()}: {self.height}cm, {self.age_in_days} days old")

if	__name__ == "__main__":
	rose = Plant("rose", 25, 30)
	sunflower = Plant("sunflower", 80, 45)
	cactus = Plant("cactus", 15, 120)
	rose.show()
	sunflower.show()
	cactus.show()