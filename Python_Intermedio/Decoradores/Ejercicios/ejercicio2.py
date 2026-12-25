#Cree un decorador que se encargue de revisar si todos los parámetros de la función que decore son números, y arroje una excepción de no ser así.

def validate_number(func):
    def wrapper(*args):
        for value in args:
            if not isinstance(value, (int, float)) or not isinstance(value, bool):
                raise ValueError("One of the values ​​is not a number.")
        func(*args)
    return wrapper
@validate_number
def numbers(*args):
    for value in args:
        print(value)
try:
    numbers(1,2,4,5,6,7,4.5,False)
except ValueError as ex:
    print(ex)