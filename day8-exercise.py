# Exercise 1
word = "hello python programming"
print(word.upper())
print(word.lower())
print(word.title())
print(word.capitalize())

# Exercise 2
name = " Hilary "
print(name.strip())

# Exercise 3
text = "I am learning Java."
print(text.replace("Java", "Python"))

# Exercise 4
with open("myinfo.txt", "w") as file:
  file.write(input("Name: " + "\n"))
  file.write(input("Age: " + "\n"))
  file.write(input("Course: " + "\n"))

# Exercise 5
file = open("myinfo.txt", "r")
content = file.read()
print(content)
file.close()

# Exercise 6
file = open("myinfo.txt", "a")
file.write(input("Country: " + "\n"))
file.close()

# Exercise 7
try:
  number = int(input("Enter a number: "))
  print(number)
  
except ValueError:
  print("Invalid input")

# Exercise 8
name = input("Name: ")

try:
  age = int(input("Age: "))

  with open("student.txt", "w") as file:
    file.write("Name: " + name\n)
    file.write("Age: " + str(age))

except ValueError:
  print("Invalid input")
