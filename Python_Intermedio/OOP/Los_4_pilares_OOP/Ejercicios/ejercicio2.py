from abc import ABC, abstractmethod
from math import pi

class Shape(ABC):
    def __init__(self, *args):
        self.args = args
        for number in args:
            if number < 0:
                raise ValueError("There is a negative value; the values ​​must be positive.")


    @abstractmethod
    def calculate_perimeter(self):
        pass
    @abstractmethod
    def calculate_area(self):
        pass

#Area of ​​the circle (A = pi r^2), perimeter P = 2 × π × r
class Circle(Shape):
    def calculate_perimeter(self):
        if not self.args or len(self.args) >= 2:
            raise ValueError("You must enter the radius of the circle.") 
        perimeter = 2 * pi * self.args[0]
        return(f"Circle Perimeter: {perimeter:.2f}") 


    def calculate_area(self):
        if not self.args or len(self.args) >= 2:
            raise ValueError("You must enter the radius of the circle.") 
        area = pi * self.args[0]
        return (f"Circle Area: {area:.2f}") 


#Area (A = L^2), perimeter P = 4*L
class Square(Shape):
    
    def calculate_perimeter(self):
        if not self.args or len(self.args) >= 2:
            raise ValueError("You must enter one of its sides") 
        return (f"Square Perimeter: {self.args[0]*4} ")
    def calculate_area(self):
        if not self.args or len(self.args) >= 2:
            raise ValueError("You must enter one of its sides") 
        return (f"Square Area: {self.args[0]**2} ")


#Area (A = b * h), perimeter (P = 2b + 2h)
class Rectangle(Shape):
    def calculate_perimeter(self):
        if not self.args or len(self.args) != 2:
            raise ValueError("You must enter the base and height.")
        return (f"Rectangle Perimeter: {2*self.args[0] + 2*self.args[1] } ")


    def calculate_area(self):
        if not self.args or len(self.args) != 2:
            raise ValueError("You must enter the base and height.") 
        return (f"Rectangle Perimeter: {self.args[0]*self.args[1]} ")

try:
    circle = Circle(2)
    square = Square(2)
    rectangle = Rectangle(250,300)
    print(circle.calculate_perimeter())
    print(circle.calculate_area())

    print(square.calculate_perimeter())
    print(square.calculate_area())

    print(rectangle.calculate_perimeter())
    print(rectangle.calculate_area())

except ValueError as e:
    print(e)
