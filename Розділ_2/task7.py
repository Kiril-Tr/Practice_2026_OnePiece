class Animal:
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Dog: Woof!")

class Cat(Animal):
    def sound(self):
        print("Cat: Meow!")

class Cow(Animal):
    def sound(self):
        print("Cow: Moo!")

animals = [Dog(), Cat(), Cow()]

for animal in animals:
    animal.sound()