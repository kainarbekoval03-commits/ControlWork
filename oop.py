class Person:
    def __init__(self):
        self._age = 0  # приватный атрибут

    def set_age(self, age):
        if age < 0:
            raise ValueError("Возраст не может быть отрицательным")
        self._age = age

    def get_age(self):
        return self._age


# p = Person()
# p.set_age(25)
# print(p.get_age())

# p.set_age(-5)

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "I am an animal"


class Dog(Animal):
    def speak(self):
        return "Woof"


# dog = Dog("Buddy")
# print(dog.name, dog.speak())  # Buddy Woof

class Cat(Animal):
    def speak(self):
        return "Meow"

# cat = Cat("Kitty")
# print(cat.name, cat.speak())  # Kitty Meow

class Vehicle:
    def move(self):
        return "Vehicle is moving"


class Car(Vehicle):

    def move(self):
        return "Car is driving"

def move(car):
    return car.move()


# car = Car()
# print(move(car))   # Car is driving


class Bicycle(Vehicle):
    def move(self):
        return "Bicycle is pedaling"


def move(vehicle):
    return vehicle.move()


# bike = Bicycle()
# print(move(bike))  # Bicycle is pedaling

from abc import ABC, abstractmethod
import math


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

rect = Rectangle(10, 5)
print(rect.area())    # 50

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

circle = Circle(7)
print(circle.area())



