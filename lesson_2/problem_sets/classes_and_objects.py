# 1.
class Person:
    def __init__(self, name):
        self.name = name

bob = Person('bob')
print(bob.name)           # bob
bob.name = 'Robert'
print(bob.name)           # Robert

# 2.
class Person:
    def __init__(self, name):
        name_lst = name.split()
        self.first_name = name_lst[0]

        if len(name_lst) > 1:
            self.last_name = name_lst[1]
        else:
            self.last_name = ''

    @property
    def name(self):
        return f'{self.first_name} {self.last_name}'.strip()

    @property
    def first_name(self):
        return self._first_name

    @first_name.setter
    def first_name(self, first_name):
        self._first_name = first_name

    @property
    def last_name(self):
        return self._last_name

    @last_name.setter
    def last_name(self, last_name):
        self._last_name = last_name
    
bob = Person('Robert')
print(bob.name)             # Robert
print(bob.first_name)       # Robert
print(repr(bob.last_name))  # ''
bob.last_name = 'Smith'
print(bob.name)             # Robert Smith

# 3.
class Person:
    def __init__(self, name):
        self.name = name

    @property
    def name(self):
        return f'{self.first_name} {self.last_name}'.strip()

    @name.setter
    def name(self, name):
        name_lst = name.split()

        self.first_name = name_lst[0]
        if len(name_lst) > 1:
            self.last_name = name_lst[1]
        else:
            self.last_name = ''
        
bob = Person('Robert')
print(bob.name)             # Robert
print(bob.first_name)       # Robert
print(repr(bob.last_name))  # ''
bob.last_name = 'Smith'
print(bob.name)             # Robert Smith

bob.name = 'Prince'
print(bob.first_name)       # Prince
print(repr(bob.last_name))  # ''

bob.name = 'John Adams'
print(bob.first_name)       # John
print(bob.last_name)        # Adams

# 4.
bob = Person('Robert Smith')
rob = Person('Robert Smith')

bob.name == rob.name # returns True

# 5. 
bob = Person('Robert Smith')
print(f"The person's name is: {bob}")

# The person's name is: <object's location in memory>
# The person's name is: <__main__.Person object at 0x1112371d0>

# 6. 
class Person:
    def __init__(self, name):
        self.name = name

    @property
    def name(self):
        return f'{self.first_name} {self.last_name}'.strip()

    @name.setter
    def name(self, name):
        name_lst = name.split()

        self.first_name = name_lst[0]
        self.last_name = name_lst[1] if len(name_lst) > 1 else ''

    def __str__(self):
        return self.name

bob = Person('Robert Smith')
print(f"The person's name is: {bob}") # The person's name is Robert Smith