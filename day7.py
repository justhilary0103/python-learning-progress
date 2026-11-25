# Functions
def addnumbers(a, b):
  print(a + b)

addnumbers(10, 20)
addnumbers(30, 40)

def greet():
  print("Welcome to python!")

greet() # called function

# Parameters and Arguments
def greet(name): # parameter
  print("Hello,", name)

greet("Hilary") # argument

# Multiple parameters
def student_info(name, age):
  print("Name: ", name)
  print("Age: ", age)

student_info("Hilary", 20)

# Return Statement
def add_numbers(a, b):
    print(a + b) # 30

result = add_numbers(10, 20)

print(result) # None

def add_numbers(a, b):
    return a + b 

result = add_numbers(10, 20)
print(result)

# Calculate average of three marks
def calculate_average(mark1, mark2, mark3):
    average = (mark1 + mark2 + mark3) / 3
    return average

m1 = float(input("Enter first mark: "))
m2 = float(input("Enter second mark: "))
m3 = float(input("Enter third mark: "))

result = calculate_average(m1, m2, m3)

print("Average:", result)

# Login Function
def login(username, password):
    if username == "admin" and password == "12345":
        return "Login successful"
    else:
        return "Login failed"

result = login("admin", "12345")

print(result)