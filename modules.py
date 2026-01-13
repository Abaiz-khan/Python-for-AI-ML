import math

num = math.sqrt(16)
print(num)

# importing specific items form a module
from math import sqrt,pi

print(sqrt(11))

import random

number = random.randint(1,10)
choice = random.choice(["apple","banana","orange"])

print(number,choice)

# many important ibraries like os,json and daytime etc etc 
import datetime 
today = datetime.date.today()
print(today)

import os
current_dir = os.getcwd()
print(current_dir)

