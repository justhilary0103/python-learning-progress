Exercise 5
number = int(input("Enter a number: "))
if number % 2 == 0:
  print("Even")
else: 
  print("Odd")

Exercise 6
mark = int(input("Enter a mark: "))
if mark < 0 or mark > 100:
  print("Invalid mark")
elif mark >= 80:
  print("A")
elif mark >= 70:
  print("B")
elif mark >= 60:
  print("C")
elif mark >= 50:
  print("D")
else: 
  print("Fail")

Exercise 7
username = input("Enter a username: ")
password = input("Enter a password: ")

if username == "admin":
  if password == "12345":
    print("Login successful")
  else:
    print("Incorrect password")
else:
  print("Incorrect username")

