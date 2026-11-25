# create a file 
file = open("student.txt", "w")

file.write("Name: Hilary\n")
file.write("Course: Information Security\n")

file.close()

# read a file
file = open("student.txt", "r")

content = file.read()
print(content)

file.close()

# add info
file = (open("student.txt", "a"))

file.write("Country: Malaysia\n")

file.close()

# with open: no need to call close()
with open("student.txt", "r") as file:
    content = file.read()
    print(content)

with open("student.txt", "r") as file:
    print(file.read()) # read entire file

with open("student.txt", "r") as file:
    print(file.readline()) # reads one line at a time

with open("student.txt", "r") as file:
    print(file.readlines()) # reads all lines and store them as a list


# try, except
try:
    number = int(input("Enter a number: "))
    print(number)

except ValueError:
    print("Please enter a valid number.")

# else
try:
    number = int(input("Enter a number: "))

except ValueError:
    print("Invalid input")

else: # executes when no error in try block
    print("Your number is: ", number)

# finally
try:
    number = int(input("Enter a number: "))

except ValueError:
    print("Invalid input")

finally: # executes whether an exception occurs or not
    print("Program finished")

