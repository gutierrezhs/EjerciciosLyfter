def read_number(message):
    """Ask the user for a number. Return None if it is not valid."""
    text = input(message).strip().replace(",", ".")
    try:
        return float(text)
    except ValueError:
        print("Error: you must enter a valid number.")
        return None


def format(number):
    return str(int(number)) if number == int(number) else str(number)


def mostrar_menu(current):
    print("\n==============================")
    print(f"  Número actual: {format(current)}")
    print("==============================")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Borrar resultado")
    print("0. Salir")


def main():
    current = 0.0

    while True:
        mostrar_menu(current)
        opcion = input("Selecciona una opción: ").strip()
        try:
            if opcion not in ("0", "1", "2", "3", "4", "5"):
               raise ValueError("\nError: invalid option. Choose a number from 0 to 5.")
                
            if opcion == "0":
                print("¡Hasta la proxima!")
                break

            if opcion == "5":
                current = 0.0
                print("Resultado borrado.")
                continue

            number = read_number("Ingresa el número: ")
            if number is None:
               continue
            if opcion == "1":
               current += number
            elif opcion == "2":
                current -= number
            elif opcion == "3":
                current *= number
            elif opcion == "4":
                if number == 0:
                    print("Error: no se puede dividir entre cero.")
                    continue
                current /= number
        except ValueError as ex:
            print(ex)

if __name__ == "__main__":
    main()
