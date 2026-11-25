# Module
import math

print(math.sqrt(16)) # square root
print(math.pi) # pi
print(math.ceil(4.2)) # round up
print(math.floor(4.8)) # round down
print(math.pow(2, 3)) # 2 to the power of 3

import random
number = random.randint(1, 10) # generates a random integer between 1 and 10, including both 1 and 10
print(number)

fruits = ["Apple", "Banana", "Orange"]
print(random.choice(fruits))

import datetime
now = datetime.datetime.now()
print(now) # 2026-11-21 18:30:00
print(now.year) # 2026
print(now.month) # 11
print(now.day) # 21

# Ways to ipmport modules
import math
print(math.sqrt(25)) # import whole module

from math import sqrt
print(sqrt(25)) # import at a specific func

import datetime as dt
print(dt.datetime.now()) # Give the module an alias

# Practical application: Simple login system
import datetime

def login(username, password):

    if username == "admin" and password == "12345":
        return True
    else:
        return False


username = input("Enter username: ")
password = input("Enter password: ")

if login(username, password):
    print("Login successful!")

    now = datetime.datetime.now()
    print("Login time:", now)

else:
    print("Login failed!")