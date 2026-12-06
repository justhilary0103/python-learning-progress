# Exercise 1
def greet():
  print("Hello, welcome to python!")

greet()

# Exercise 2
def greet_user(name):
  print("Hello", name)

greet_user("Hilary")

# Exercise 3 
def add_numbers(a, b):
  return a + b

result = add_numbers(10, 20)
print(result)

# Exercise 4
def check_number(number):
  if number % 2 == 0:
    print("Even")
  else:
    print("Odd")

number = int(input("Enter a number: "))

check_number(number)

# Exercise 5
def calculate_average(a, b, c):
  average = (a + b + c)/3
  return average

a = float(input("Enter: "))
b = float(input("Enter: "))
c = float(input("Enter: "))

result = calculate_average(a, b, c)

print("Average: ", result)

# Exercise 6
def login(username, password):
  if username == "admin" and password == "12345":
    print("Login successful")
  else:
    print("Login failed")

username = input("Enter username: ")
password = input("Enter password: ")

result = login(username, password)
print(result)
