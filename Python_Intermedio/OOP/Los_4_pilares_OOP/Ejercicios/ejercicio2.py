from abc import ABC, abstractmethod
from math import pi

class Shape(ABC):
    def validate_positive(self, value, name):
        if value <= 0:
            raise ValueError(f"The parameter {name} must be greater than zero. Received: {value}")

    @abstractmethod
    def calculate_area(self):
        pass

    @abstractmethod
    def calculate_perimeter(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.validate_positive(radius, "radius")
        self.radius = radius

    def calculate_area(self):
        return pi * (self.radius ** 2)

    def calculate_perimeter(self):
        return 2 * pi * self.radius

class Rectangle(Shape):
    def __init__(self, width, height):
        self.validate_positive(width, "width")
        self.validate_positive(height, "height")
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height

    def calculate_perimeter(self):
        return 2 * (self.width + self.height)

class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)


if __name__ == "__main__":
    try:
        circle = Circle(5)
        print(f"Círcle -> Area: {circle.calculate_area():.2f}")
        print(f"Círcle -> Perimeter: {circle.calculate_perimeter():.2f}")

        rectangle = Rectangle(5, 4)
        print(f"Rectangle -> Area: {rectangle.calculate_area():.2f}")
        print(f"Rectangle -> Perimeter: {rectangle.calculate_perimeter():.2f}")
        
        square = Square(5)
        print(f"Square -> Area: {square.calculate_area():.2f}")
        print(f"Square -> Perimeter: {square.calculate_perimeter():.2f}")
    except ValueError as e:
        print(f"Error: {e}")

