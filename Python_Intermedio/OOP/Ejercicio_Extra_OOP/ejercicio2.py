class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "It makes a sound"

class Dog(Animal):
    def speak(self):
        return "Guau"

class Cat(Animal):
    def speak(self):
        return "Miau"

dog1 = Dog("Firulais")
print(dog1.speak())

cat = Cat("Moon")
print(cat.speak())

