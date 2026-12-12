class Circle:
    def __init__(self, radius):
        self.radius = radius

    def ger_area(self):
        return 3.14 * self.radius ** 2

circle1 = Circle(5)
print(circle1.ger_area())


