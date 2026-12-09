# 1. For each of the following pairs of classes, try to determine whether they have an "is-a" or "has-a" relationship or neither.
# Car, Engine => has-a, Teacher, Student => has-a, Flag, Color => has-a, Apple, Orange => neither, Ship, Vessel => is-a, Home, Structure => is-a, Circle, Shape => is-a

# 2.
class Vehicle:
    vehicle_count = 0

    def __init__(self):
        Vehicle.vehicle_count += 1

    @classmethod
    def vehicles(cls):
        return Vehicle.vehicle_count

class Car(Vehicle):
    pass
        
class Truck(Vehicle):
    pass

class Boat(Vehicle):
    pass

car1 = Car()
print(Car.vehicles())     # 1
car2 = Car()
car3 = Car()
car4 = Car()
print(Car.vehicles())     # 4
truck1 = Truck()
truck2 = Truck()
print(Truck.vehicles())   # 6
boat1 = Boat()
boat2 = Boat()
print(Boat.vehicles())    # 8


# 3.
class SignalMixin:
    def signal_left(self):
        print(f'Signalling left')

    def signal_right(self):
        print(f'Signalling right')

    def signal_off(self):
        print(f'Signal is now off')

class Vehicle:
    vehicle_count = 0

    def __init__(self):
        Vehicle.vehicle_count += 1

    @classmethod
    def vehicles(cls):
        return Vehicle.vehicle_count

class Car(SignalMixin, Vehicle):
    pass
        
class Truck(SignalMixin, Vehicle):
    pass

class Boat(Vehicle):
    pass

car1 = Car()
truck1 = Truck()

car1.signal_left()       # Signalling left
truck1.signal_right()    # Signalling right
car1.signal_off()        # Signal is now off
truck1.signal_off()      # Signal is now off
boat1.signal_left()
# AttributeError: 'Boat' object has no attribute
# 'signal_left'

# 4. Print the method resolution order for cars, trucks, boats, and vehicles as defined in the previous exercise.
print(Car.mro()) # [<class '__main__.Car'>, <class '__main__.SignalMixin'>, <class '__main__.Vehicle'>, <class 'object'>]
print(Truck.mro()) # [<class '__main__.Truck'>, <class '__main__.SignalMixin'>, <class '__main__.Vehicle'>, <class 'object'>]
print(Boat.mro()) # [<class '__main__.Boat'>, <class '__main__.Vehicle'>, <class 'object'>]
print(Vehicle.mro()) # [<class '__main__.Vehicle'>, <class 'object'>]

# 5. Refactor the Car and Truck classes below to use inheritance for as much behaviour as possible: 
class Vehicle:
    
    def __init__(self, fuel_capacity, mpg):
        self.capacity = fuel_capacity
        self.mpg = mpg

    def max_range_in_miles(self):
        return self.capacity * self.mpg

class Car(Vehicle):

    def __init__(self, fuel_capacity, mpg):
        super().__init__(fuel_capacity, mpg)

    def family_drive(self):
        print('Taking the family for a drive')

class Truck(Vehicle):

    def __init__(self, fuel_capacity, mpg):
        super().__init__(fuel_capacity, mpg)

    def hookup_trailer(self):
        print('Hooking up trailer')

car = Car(12.5, 25.4)
truck = Truck(150.0, 6.25)

print(car.max_range_in_miles())         # 317.5
print(truck.max_range_in_miles())       # 937.5

car.family_drive()     # Taking the family for a drive
truck.hookup_trailer() # Hooking up trailer

try:
    truck.family_drive()
except AttributeError:
    print('No family_drive method for Truck')
# No family_drive method for Truck

try:
    car.hookup_trailer()
except AttributeError:
    print('No hookup_trailer method for Car')
# No hookup_trailer method for Car