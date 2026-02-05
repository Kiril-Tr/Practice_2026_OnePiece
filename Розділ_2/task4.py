class Car:
    def __init__(self, make, year, mileage):
        self.make = make
        self.year = year
        self.mileage = mileage

    def drive(self, km):
        self.mileage += km

    def info(self):
        print(f"Car: {self.make} | Year: {self.year} | Mileage: {self.mileage} km")

    def __str__(self):
        return f"{self.make} ({self.year}) - {self.mileage} km"

my_car = Car("Toyota Camry", 2022, 15000)

my_car.info()
my_car.drive(350)
print(my_car)