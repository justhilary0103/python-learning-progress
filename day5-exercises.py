from abc import ABC, abstractmethod

# Password Attempts
attempt = 1

while attempt <= 3:
    password = input("Enter password: ")

    if password == "admin123":
        print("Login successful")
        break
    else:
        print("Incorrect password")

    attempt += 1

# Multiplication table
number = int(input("Enter a number: "))

# Exercise 1
for i in range(1, 11):
    print(number, "x", i, "=", number * i)
# Exercise 2
for i in range(1,11):
  print(i)
# Exercise 3
for i in range(2,21,2):
  print(i)
# Exercise 4
count = 5
while count > 0:
  print(count)
  count -= 1
# Exercise 5
print("Start!")

num = int(input("Enter a number:"))
for i in range(1,11):
  print(num, "x", i, "=", num * i)

attempt = 1

while attempt < 4:
  password = input("Enter password: ")
  if password == "admin123":
    print("Login")
    break
  else:
    print("Failed")
  attempt += 1
else:
  print("Account locked")
