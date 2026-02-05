class Car:
    def __init__(self, make, mileage):
        self.make = make
        self._mileage = mileage

    @property
    def mileage(self):
        return self._mileage

    @mileage.setter
    def mileage(self, value):
        if value < 0:
            print(f"Error: Mileage cannot be negative! (Attempted: {value})")
        else:
            self._mileage = value

my_car = Car("Tesla Model S", 15000)
print(f"Initial: {my_car.mileage}")

my_car.mileage = 15500
print(f"Updated: {my_car.mileage}")

my_car.mileage = -100
print(f"Final: {my_car.mileage}")