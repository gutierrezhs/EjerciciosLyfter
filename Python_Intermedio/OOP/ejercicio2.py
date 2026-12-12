class Bus:
    
    def __init__(self, max_passengers):
        self.max_passengers = max_passengers
        self.current_passengers = 0

    def add_passenger(self):
        if self.current_passengers < self.max_passengers:
            self.current_passengers += 1
            return f"The bus is carrying {self.current_passengers} passengers."
        else:
            return "Bus is full"

    def remove_passenger(self):
        if self.current_passengers > 0:
            self.current_passengers -= 1
            if self.current_passengers == 0:
                return "The bus is empty."
            
            else:
                return f"The bus is carrying {self.current_passengers} passengers."


passenger_bus = Bus(50)
print(passenger_bus.add_passenger())
print(passenger_bus.add_passenger())
print(passenger_bus.add_passenger())
print(passenger_bus.remove_passenger())
print(passenger_bus.remove_passenger())
print(passenger_bus.remove_passenger())