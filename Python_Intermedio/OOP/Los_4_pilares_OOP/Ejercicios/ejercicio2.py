from abc import ABC, abstractmethod
from math import pi

class Shape(ABC):

    @abstractmethod
    def calculate_perimeter(self, *args):
        pass
    @abstractmethod
    def calculate_area(self, *args):
        pass

#Area of ​​the circle (A = pi r^2), perimeter P = 2 × π × r
class Circle(Shape):
    def calculate_perimeter(self, *args):
        if not args or len(args) >= 2:
            raise ValueError("You must enter the radius of the circle.") 
        perimeter = 2 * pi * args[0]
        return(f"Circle Perimeter: {perimeter:.2f}") 


    def calculate_area(self, *args):
        if not args or len(args) >= 2:
            raise ValueError("You must enter the radius of the circle.") 
        area = pi * args[0]
        return (f"Circle Area: {area:.2f}") 


#Area (A = L^2), perimeter P = 4*L
class Square(Shape):
    def calculate_perimeter(self, *args):
        if not args or len(args) >= 2:
            raise ValueError("You must enter one of its sides") 
        return (f"Square Perimeter: {args[0]*4} ")
    def calculate_area(self, *args):
        if not args or len(args) >= 2:
            raise ValueError("You must enter one of its sides") 
        return (f"Square Area: {args[0]**2} ")


#Area (A = b * h), perimeter (P = 2b + 2h)
class Rectangle(Shape):
    def calculate_perimeter(self, *args):
        if not args or len(args) != 2:
            raise ValueError("You must enter the base and height.")
        return (f"Rectangle Perimeter: {2*args[0] + 2*args[1] } ")


    def calculate_area(self, *args):
        if not args or len(args) != 2:
            raise ValueError("You must enter the base and height.") 
        return (f"Rectangle Perimeter: {args[0]*args[1]} ")

circle = Circle()
square = Square()
rectangle = Rectangle()
try:
    print(circle.calculate_perimeter(2))
    print(circle.calculate_area(2))

    print(square.calculate_perimeter(2))
    print(square.calculate_area(2))

    print(rectangle.calculate_perimeter(2,5))
    print(rectangle.calculate_area(2,5))

except ValueError as e:
    print(e)
