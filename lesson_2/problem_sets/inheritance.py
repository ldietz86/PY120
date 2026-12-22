# 1.
class Dog:
    def speak(self):
        return 'bark!'

    def sleep(self):
        return 'sleeping!'

class Bulldog(Dog):
    def sleep(self):
        return 'snoring!'

teddy = Dog()
print(teddy.speak())      # bark!
print(teddy.sleep())      # sleeping!

freddy = Bulldog()
print(freddy.sleep()) # snoring!

# 2.
class Pet:
    def speak(self):
        pass

    def sleep(self):
        return 'sleeping!'

    def run(self):
        return 'running!'

    def jump(self):
        return 'jumping!'

class Dog(Pet):
    def speak(self):
        return 'bark!'

    def fetch(self):
        return 'fetching!'

class Bulldog(Dog):
    def sleep(self):
        return 'snoring!'

class Cat(Pet):
    def speak(self):
        return 'meow!'

mima = Cat()
mima.jump() # jumping!
mima.sleep() # sleeping!
mima.fetch() # AttributeError: : 'Cat' object has no attribute 'fetch'

# 3.           Pet
#              / \
#            Dog  Cat
#            /
#         Bulldog

# 4. 
# The MRO for Bulldog is: Bulldog -> Dog -> Pet -> object
# The MRO for Cat is: Cat -> Pet -> Object

print(Bulldog.mro()) # [<class '__main__.Bulldog'>, <class '__main__.Dog'>, <class '__main__.Pet'>, <class 'object'>]
print(Cat.mro()) # [<class '__main__.Cat'>, <class '__main__.Pet'>, <class 'object'>]