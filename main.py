
# 18-m
class Building:
    def __init__(self, floors, area, location):
        self.floors = floors
        self.area = area
        self.location = location

    def build(self):
        print("Bino qurilmoqda")


class House(Building):
    def __init__(self, floors, area, location, rooms, price):
        super().__init__(floors, area, location)
        self.rooms = rooms
        self.price = price

    def build(self):
        super().build()
        print(f"Xonalar soni: {self.rooms}")

    def show_price(self):
        print(f"Narxi: {self.price}")


h = House(2, 120, "Toshkent", 5, 50000)
h.build()
h.show_price()

