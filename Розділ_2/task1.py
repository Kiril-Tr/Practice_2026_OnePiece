import math

def rect_area(width, height):
    return width * height

def circle_area(radius):
    return math.pi * radius ** 2

print(f"Procedural Rectangle: {rect_area(10, 5)}")
print(f"Procedural Circle: {circle_area(7):.2f}")

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

rect = Rectangle(10, 5)
circ = Circle(7)

print(f"OOP Rectangle: {rect.area()}")
print(f"OOP Circle: {circ.area():.2f}")