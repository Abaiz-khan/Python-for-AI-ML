# definig function

def greet():
    print("hello")
    pass   
               # function dosent return anything thus used pass
greet()

def add(a,b):
    c = a + b
    print(c)
    
add(1,2);

# capital letters are reserved for classes

def check_weather(tem):
    if tem > 25:
        print("hot")
check_weather(100)

def greet(name):
    print(f"hello {name}")

greet("abaiz")

def total_cost(original_cost,tax,gst):
    t_cost = original_cost + tax + gst
    print(f"so the roginal ocst is, {t_cost}")

total_cost(1,2,3)

# global vs local var skipping 

discount = 10
def check(a):
    discount=20
    c = a - discount
    print(discount)
check(1)

print(discount)

# returning values

def returning(a,b):
    return a*b

result = returning(1,2)
print(result)

def area(width,height):
     area = width*height
     return area

result = area(22,33)
print(result)

# multiple returns
def multiple():
    numbers = [1,2,3,4]
    first_number = numbers[0]
    last_number = numbers[-1]
    return first_number, last_number

f,l=multiple()
print(f,l)

# we can use function inside function and then in loops, conditions etc etc 


# external tools
# importing packages

