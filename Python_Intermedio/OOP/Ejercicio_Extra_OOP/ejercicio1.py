class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        
        
    def validate_numbers(self):    
        if self.width <= 0 or self.height <= 0:
            raise ValueError("Width and height must be positive numbers.")

    def get_area(self):
        self.validate_numbers()
        return self.width * self.height

    def get_perimeter(self):
        self.validate_numbers()
        return 2 * (self.width + self.height)

rectangle1 = Rectangle(5, 8)
try:
    print(f"Area of rectangle1: {rectangle1.get_area()}")
    print(f"Perimeter of rectangle1: {rectangle1.get_perimeter()}")
except ValueError as e:
    print(f"Error: {e}")