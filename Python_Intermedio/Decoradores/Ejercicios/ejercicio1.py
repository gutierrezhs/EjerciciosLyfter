#Cree un decorador que haga print de los parámetros y retorno de la función que decore.

def print_parameters(func):
    def wrapper(number1, number2):
        print(f"[{func.__name__}] parameters: ({number1} y {number2})")
        result = func(number1, number2)
        print(f"[{func.__name__}] returning: {result!r}")
        return result
    return wrapper

@print_parameters
def calculate_add(number1, number2):
    sum_number = number1 + number2
    return (f"The sum of {number1} and {number2} is: {sum_number}")


calculate_add(5,4)