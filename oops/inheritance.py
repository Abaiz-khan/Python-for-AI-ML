# example create a class animal with inheritance

class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating.")

    def sleep(self):
        print(f"{self.name} is sleeping.")

class Dog(Animal):
    def bark(self):
        print(f"{self.name} says Woof!")

class Cat(Animal):
    def meow(self):
        print(f"{self.name} says Meow!")

milo = Dog("Milo")
milo.eat()
milo.bark()

tom = Cat("Tom")
tom.sleep()
tom.meow()

class Cat(Animal):
    def __init__(self, name, color):
        super().__init__(name)
        self.color = color

    def meow(self):
        print(f"{self.name} the {self.color} cat says Meow!")

# When both parent and child need parameters, we pass parent parameters using super().__init__()
# and initialize child-specific attributes locally.


# we can oover right the methods of parent class in child class
class Dog(Animal):
    def bark(self):
        print(f"{self.name} says Woof!")

    def eat(self):  # overriding the eat method
        print(f"{self.name} is eating dog food.")

rex = Dog("Rex")
rex.eat()  # calls the overridden method in Dog class
rex.bark()

# both function based and class based can achive same outputs but class based is more organized and reusable
# classes also support inheritance which allows us to create a new class based on an existing class      
# this promotes code reusability and logical structure
# in inheritance the child class inherits the properties and methods of parent class
# the child class can also have its own properties and methods
# the child class can also override the methods of parent class to provide specific implementation


