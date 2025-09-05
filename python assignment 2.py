# -------------------------------
# Question 1
# -------------------------------

class Vehicle:
    def move(self):
        print("The vehicle is moving")

class Car(Vehicle):
    def move(self):
        print("The car is driving on the road")

class Bike(Vehicle):
    def move(self):
        print("The bike is being ridden on the path")

# Testing
v = Vehicle()
c = Car()
b = Bike()

v.move()
c.move()
b.move()


# -------------------------------
# Question 2
# -------------------------------

import math

class Shape:
    def calculate_area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return math.pi * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height

def total_area(shapes):
    total = 0
    for shape in shapes:
        total += shape.calculate_area()
    return total

# Testing
shapes = [Circle(5), Rectangle(4, 6), Circle(3)]
print("Total area of all shapes:", total_area(shapes))


# -------------------------------
# Question 3
# -------------------------------

class Shape:
    def __init__(self):
        print("Shape constructor called")

    def calculate_area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__()  # calling Shape constructor
        self.width = width
        self.height = height

    def calculate_area(self):
        # Use super() even though Shape.calculate_area does nothing
        super().calculate_area()
        return self.width * self.height

# Testing
r = Rectangle(5, 7)
print("Area of rectangle:", r.calculate_area())


# -------------------------------
# Question 4
# -------------------------------

class Dog:
    def make_sound(self):
        return "Woof!"

class Cat:
    def make_sound(self):
        return "Meow!"

def process_sound(sound_object):
    print(sound_object.make_sound())

# Testing
dog = Dog()
cat = Cat()

process_sound(dog)
process_sound(cat)


# -------------------------------
# Question 5
# -------------------------------

from abc import ABC, abstractmethod

class FileHandler(ABC):
    @abstractmethod
    def read(self):
        pass

    @abstractmethod
    def write(self, data):
        pass

class TextFileHandler(FileHandler):
    def read(self):
        print("Reading data from text file")

    def write(self, data):
        print(f"Writing '{data}' to text file")

class BinaryFileHandler(FileHandler):
    def read(self):
        print("Reading data from binary file")

    def write(self, data):
        print(f"Writing binary data: {data}")

# Testing
text_handler = TextFileHandler()
binary_handler = BinaryFileHandler()

text_handler.read()
text_handler.write("Hello World")

binary_handler.read()
binary_handler.write(b"\x41\x42")
