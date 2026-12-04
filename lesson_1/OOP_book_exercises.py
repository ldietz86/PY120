"""
The Object Model

1. How do we create a class and an object in Python?
   Write a program that defines a class and creates two objects from that class. The class should have at least one instance variable that gets initialized by the initializer.
   What class you create doesn't matter, provided it satisfies the above requirements.

2. Given an instance of a Foo object, show two ways to print I am a Foo object without hardcoding the word Foo.
"""

# 1
class EspressoMachine:
    def __init__(self, name):
        self.name = name

machine1 = EspressoMachine('Breville')
machine2 = EspressoMachine('DeLonghi')

# 2
class Foo:
    pass

foo = Foo()

print(f'I am a {type(foo).__name__} object')
print(f'I am a {foo.__class__.__name__} object')

"""
Classes and Objects

1. Create a Car class that meets these requirements:

    Each Car object should have a model, model year, and color provided at instantiation time.
    You should have an instance variable that keeps track of the current speed. Initialize it to 0 when you instantiate a new car.
    Create instance methods that let you turn the engine on, accelerate, brake, and turn the engine off. Each method should display an appropriate message.
    Create a method that prints a message about the car's current speed.
    Write some code to test the methods.

2. Using decorators, add getter and setter methods to your Car class so you can view and change the color of your car. 
   You should also add getter methods that let you view but not modify the car's model and year. Don't forget to write some tests.

3. Add a method to the Car class that lets you spray paint the car a specific color. Don't use a setter method for this. 
   Instead, create a method whose name accurately describes what it does. Don't forget to test your code.

4. Add a class method to your Car class that calculates and prints any car's average gas mileage (miles per gallon). 
   You can compute the mileage by dividing the distance traveled (in miles) by the fuel burned (in gallons).

5. Create a Person class with two instance variables to hold a person's first and last names. The names should be passed to the constructor as arguments and stored separately. The first and last names are required and must consist entirely of alphabetic characters.
   - The class should also have a getter method that returns the person's name as a full name (the first and last names are separated by spaces), with both first and last names capitalized correctly.
   - The class should also have a setter method that takes the name from a two-element tuple. These names must meet the requirements given for the constructor.

6. Going back to your solution to exercise 1, refactor the code to replace any methods that can be converted to static methods. 
   Once you have done that, ask yourself whether the conversion to a static method makes sense.
"""

# 1
class Car:
    def __init__(self, model, model_year, color):
        self.model = model
        self.model_year = model_year
        self.color = color
        self.speed = 0

    def turn_on(self):
        print('Engine is on.')

    def turn_off(self):
        self.speed = 0
        print('Engine has been turned off.')
    
    def accelerate(self):
        self.speed += 1
        print(f'{self.model} is speeding up.')
    
    def brake(self):
        self.speed -= 1
        print(f'{self.model} is slowing down.')

    def current_speed(self):
        print(f'Current speed: {self.speed}')

car1 = Car('Toyota Echo', 2000, 'red')
car1.turn_on()  
car1.accelerate()
car1.current_speed()
car1.brake()  
car1.current_speed()
car1.turn_off()

# Output:
# Engine is on.
# Toyota Echo is speeding up.
# Current speed: 1
# Toyota Echo is slowing down.
# Current speed: 0
# Engine has been turned off.

# 2
class Car:
    def __init__(self, model, model_year, color):
        self._model = model
        self._model_year = model_year
        self.color = color
        self.speed = 0

    def turn_on(self):
        print('Engine is on.')

    def turn_off(self):
        self.speed = 0
        print('Engine has been turned off.')
    
    def accelerate(self, n):
        self.speed += n
        print(f'{self.model} accelerated {n} km/h.')
    
    def brake(self, n):
        self.speed -= n
        print(f'{self.model} decelerated {n} km/h.')

    def get_current_speed(self):
        print(f'Current speed: {self.speed} km/h.')

    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, new_color):
        if not isinstance(new_color, str):
            raise TypeError('Color must be a string')
        self._color = new_color

    @property
    def model(self):
        return self._model
    
    @property
    def year(self):
        return self._model_year

car1 = Car('Toyota Echo', 2000, 'red')

print(car1.color)

car1.color = 'blue'
print(car1.color)

print(car1.model)
print(car1.year)

# Output:
# red
# blue
# Toyota Echo
# 2000

car1.color = 123 # TypeError: Color must be a string

# 3
class Car:
    def __init__(self, model, model_year, color):
        self._model = model
        self._model_year = model_year
        self._color = color
        self.speed = 0

    def turn_on(self):
        print('Engine is on.')

    def turn_off(self):
        self.speed = 0
        print('Engine has been turned off.')
    
    def accelerate(self, n):
        self.speed += n
        print(f'{self.model} accelerated {n} km/h.')
    
    def brake(self, n):
        self.speed -= n
        print(f'{self.model} decelerated {n} km/h.')

    def get_current_speed(self):
        print(f'Current speed: {self.speed} km/h.')

    def change_color(self, color):
        if not isinstance(color, str):
            raise TypeError('Color must be a string')
        self._color = color
        print(f'Your {self.model} is now {color}!')

    @property
    def color(self):
        return self._color  

    @property
    def model(self):
        return self._model
    
    @property
    def year(self):
        return self._model_year

car1 = Car('Toyota Echo', 2000, 'red')
car1.change_color('silver')
# Your Toyota Echo is now silver!

# 4
class Car:
    def __init__(self, model, model_year, color):
        self._model = model
        self._model_year = model_year
        self._color = color
        self.speed = 0

    def turn_on(self):
        print('Engine is on.')

    def turn_off(self):
        self.speed = 0
        print('Engine has been turned off.')
    
    def accelerate(self, n):
        self.speed += n
        print(f'{self.model} accelerated {n} km/h.')
    
    def brake(self, n):
        self.speed -= n
        print(f'{self.model} decelerated {n} km/h.')
    
    def get_current_speed(self):
        print(f'Current speed: {self.speed} km/h.')

    def change_color(self, color):
        if not isinstance(color, str):
            raise TypeError('Color must be a string.')
        self._color = color
        print(f'Your {self.model} is now {color}!')

    @property
    def color(self):
        return self._color  

    @property
    def model(self):
        return self._model
    
    @property
    def year(self):
        return self._model_year

    @classmethod
    def calculate_gas_mileage(cls, distance, gallons):
        print(f'{(distance / gallons):.2f} miles per gallon.')

Car.calculate_gas_mileage(217, 6)
# 36.17 miles per gallon.

# 5 
class Person:
    def __init__(self, first_name, last_name):
        self.name = (first_name, last_name)

    @property
    def name(self):
        return f'{self._first_name.capitalize()} {self._last_name.capitalize()}'

    @name.setter
    def name(self, names):
        if not isinstance(names, tuple) or len(names) != 2:
            raise ValueError('Tuple must contain two elements.')

        first, last = names
        if not isinstance(first, str) or not isinstance(last, str):
            raise TypeError ('First and last names must be strings.')

        if first.isalpha() and last.isalpha():
            self._first_name = first
            self._last_name = last
        else:
            raise ValueError('Name must be alphabetic.')

# Use the following code snippets to test your class. Since some tests cause exceptions, we've broken them into separate snippets.
# Test snippet 1:
actor = Person('Mark', 'Sinclair')
print(actor.name)              # Mark Sinclair
actor.name = ('Vin', 'Diesel')
print(actor.name)              # Vin Diesel
actor.name = ('', 'Diesel')
# ValueError: Name must be alphabetic.

# Test snippet 2:
character = Person('annIE', 'HAll')
print(character.name)          # Annie Hall
character = Person('Da5id', 'Meier')
# ValueError: Name must be alphabetic.

# Test snippet 3:
friend = Person('Lynn', 'Blake')
print(friend.name)             # Lynn Blake
friend.name = ('Lynn', 'Blake-John')
# ValueError: Name must be alphabetic.

# 6