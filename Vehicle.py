class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def move(self):
        print(f"The {self.brand} vehicle is moving...")

class Car(Vehicle):
    def __init__(self, brand, doors):
        super().__init__(brand)  
        self.doors = doors

    def move(self):
        print(f"The {self.brand} car is driving on the road with {self.doors} doors.")

class Bike(Vehicle):
    def __init__(self, brand, type_of_bike):
        super().__init__(brand)
        self.type_of_bike = type_of_bike

    def move(self):
        print(f"The {self.brand} {self.type_of_bike} bike is speeding along the street.")

class Airplane(Vehicle):
    def __init__(self, brand, airline):
        super().__init__(brand)
        self.airline = airline

    def move(self):
        print(f"The {self.brand} airplane of {self.airline} is flying in the sky.")


v1 = Car("Toyota", 4)
v2 = Bike("Yamaha", "sport")
v3 = Airplane("Boeing", "Garuda Indonesia")
vehicles = [v1, v2, v3]

for v in vehicles:
    v.move()
