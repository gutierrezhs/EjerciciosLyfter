#Cree un decorador que haga print de los parámetros y retorno de la función que decore.

def print_parameters(func):
    def wrapper(number1, number2):
        print(f"The parameters are {number1} and {number2}")
        func(number1, number2)
    return wrapper

@print_parameters
def add(number1, number2):
    print(f"The sum of {number1} and {number2} is: {number1+number2}")


add(5,4)