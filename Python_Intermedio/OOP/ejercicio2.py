class Bus:
    
    
    def __init__(self, max_passengers):
        self.max_passengers = max_passengers
        self.current_passengers = 0
        self.passenger_list = []

    def add_passenger(self, passenger):
        if len(self.passenger_list) < self.max_passengers:
            self.passenger_list.append(passenger)
            print('*'*40)
            print(f"{passenger.name} has boarded the bus.")
            return f"The bus is carrying {len(self.passenger_list)} passengers."
        else:
            print('*'*40)
            return f"{passenger.name} can enter. Bus is full"

    def remove_passenger(self, passenger):
        if len(self.passenger_list) > 0:
            self.passenger_list.pop()
            print('*'*40)
            print(f"{passenger.name} has left the bus.")
            if len(self.passenger_list) == 0:
                print('*'*40)
                return "The bus is empty."          
            else:
                print('*'*40)
                return f"The bus is carrying {len(self.passenger_list)} passengers."

class Person:
    def __init__(self, name):
        self.name = name


passenger_bus = Bus(3)

passenger1 = Person("Juan")
print(passenger_bus.add_passenger(passenger1))

passenger2 = Person("Maria")
print(passenger_bus.add_passenger(passenger2))

passenger3 = Person("Jose")
print(passenger_bus.add_passenger(passenger3))

passenger4 = Person("Ana")
print(passenger_bus.add_passenger(passenger4))

print(passenger_bus.remove_passenger(passenger1))
print(passenger_bus.remove_passenger(passenger2))
print(passenger_bus.remove_passenger(passenger3))