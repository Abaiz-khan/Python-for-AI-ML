print("-"*100)

is_logged = True
a = 10

if a == 10:
    print("can vote")

age = 17
has_license = True
can_drive = age >= 18 or has_license
print(not can_drive)

score = 10
score += 10
print(score)

first_name = "abaiz"
last_name = "khan"
full_name = first_name+last_name
print(full_name)

# f strings dynamically7

string = f"hi my name is {full_name}"
print(string)

# strung methods

text = "Dave"
print(text.upper())
print(text.lower())

# control flow
temp = 40
if temp > 25 :
    print("very hot")
elif temp > 30:
    print("very hot")
else:
    print("normal")

score = 50

if score == 50:
    print("padho bhai")
elif score > 50 and score <= 70:
    print("sahi hai beta pass")
elif score > 70 and score <= 90:
    print("perfect hai")
elif score > 90 :
    print("itnai mai tou 2 pass hojatai")
else:
    print("ghar mai bolo paper abhi nahi huwai")

if 70 <= score < 80 : # recommended tareeqa 
    print("great") 


raining = True

if raining :
    print("plan cancel")


# loops

for i in range(10):
    print(i)


for i in range(1,6):
    print(i)

for i in range(0,10,2):
    print(i)

#data structures (lists,dictionary,tuples,sets)

#lists
age = 19
has_license = False
my_list = ["shan",25,age,has_license]
reverse = my_list[-1]
print(reverse)

#index list
name=my_list[0]
print(name)

for i in range(0,4):
 new_name = my_list[i]
 print(new_name)

fruits = ["apple","orange", "banana"]
print(fruits[0:2])

print(fruits)

fruits.append("grapes") #adds at the last
fruits.insert(1,"kiwi")
print(fruits)

fruits.remove("banana")
print(fruits)
fruits.pop()
print(fruits)

del fruits[0]
print(fruits)


#list can be updated
fruits = ["apple","orange", "banana"]
fruits[0] = "dave"
print(fruits)

# list methods
numbers = [1,2,3,4,5,9,0]
print(len(numbers))
print(numbers.count(1))
print(numbers.index(4))

numbers.sort()
print(numbers)
numbers.reverse()
print(numbers)

new_numbers = numbers
print(new_numbers)

neww_numbers = numbers.copy()
print(neww_numbers)

# Exercise
numbers = [10,25,30,45,50,65,70]
print(numbers[0])
print(numbers[6])

numbers[3] = 40
print(numbers)

numbers.append(80)
print(numbers)
numbers.insert(1,15)
print(numbers)
numbers.remove(30)
print(numbers)



for num in numbers:
    if num%2 == 0:
        print(num)


numbers = [10,25,30,45,50,65,70]
new_numbers = []
counter = 0
for num in numbers:
    if num>40:
        new_numbers.append(num)
        counter += 1

print(counter)


# Dictionaries
person = {
    "name" : "abaiz",
    "age" : 23,
    "city" : "hunza"
}

print(person)
print(person["name"])

# this is mutable
person["name"]= "shan"
print(person)

person["licence"] = True
print(person)
del person["licence"]
print(person)
print(person.keys())
print(person.values())
print(person.items())

if "name" in person:
    print("found")

if "shan" in person:
    print("found")

person.update({"age":31, "job":"engineer"})
print(person)


# tuples are imutable    lists square brackets, dictionaries curly brackets tuples circle brackets

empty = ()

point = (3,5)
colors = ("red","blue")

print(point[0])
print(colors[-1])

print(colors[0:2])

# tuple unpacking
point = (3,5)
x,y = point # x=3,y=5
a,b,c = 1,2,3 # same as (1,2,3)

x,y = y, x  # swaping

# sets , Unique values so that there are no duplicates in there
empty_set = set()
numbers = {1,2,3,4,5}  # both ways work to declate sets
fruits =set(["apple","mango","mango"])
print(fruits)

# removing duplicates
scores = [85,90,85,92,90]
unique_scores = set(scores)

print(unique_scores)

scores.remove(85) # error if not found
numbers.add(100)
numbers.discard(92) # no error if not found

if "apple" in fruits:
    print("found")

# exercise
t = (10,20,30)
print(t[1])

t[0]=100
t =(4,8)
x,y = t
print(x+y)

s = {1,3,4}
s.add(20)
print(s)

s = {[1,2],3}

s = {(1,2),(3,4)}
t = (1,2,3,4,5,2)
s = set(t)
print(s)

