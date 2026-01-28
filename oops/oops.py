# classes are blueprints for creating objects
# init fucntion is a constructor that is called when an object is created
# self is a reference to the current instance of the class


class dog:
    def __init__(self,name,breed):
        self.name = name
        self.breed = breed

class cat:
    def __init__(self,name,color):
        self.name = name
        self.color = color

jerry = dog("jerry","bulldog")
print(jerry.name)
jerry.breed
        
tom = cat("tom","black")
print(tom.name)
print(tom.color)

