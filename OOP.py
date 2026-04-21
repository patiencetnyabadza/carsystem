class Car:
    def __init__(self, brand, colour):
        self.brand = brand
        self.colour = colour

    def drive(self):
        print(self.brand, "is driving")

car1 = Car("Toyota", "Red")
car1.drive()