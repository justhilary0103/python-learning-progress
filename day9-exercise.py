# Exercise 1
import math
print(math.sqrt(81))
print(math.ceil(7.3))
print(math.floor(7.9))

# Exercise 2
import random
number = random.randint(1, 100)
print(number)

# Exercise 3 
import random
country = ["Germany", "Spain", "Poland", "Brazil", "Iceland"]
print(random.choice(country))

# Exercise 4 
import datetime
now = datetime.datetime.now()
print(now)
print(now.year)
print(now.month)

# Exercise 5
import os
print(os.getcwd())

# Exercise 6
# create two python files
# calculator.py
def multiply(a, b):
  return a * b 
# main.py
import calculator

a = float(input("a: "))
b = float(input("b: "))

result = calculator.multiply(a, b)
print("Result: ", result)

# Exercise 7 Number guessing game
import random
number = (random.randint(1, 10))

chance = 1
while chance < 4:
  guess = int(input("Enter a number: "))
  if guess == number:
    print("Correct!")
    break
  else:
    print("Wrong! Try again")
  chance += 1
else: 
  print("Game over!")
  print("The actual number is", number)
