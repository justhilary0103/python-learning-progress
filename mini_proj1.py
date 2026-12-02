print("===STUDENT INFORMATION SYSTEM===")

name = input("Enter student name: ")
age = (input("Enter student age: "))
course = input("Enter course name: ")
m1 = float(input("\nEnter mark 1: "))
m2 = float(input("Enter mark 2: "))
m3 = float(input("Enter mark 3: "))

student = {
    "name" : name,
    "age" : age,
    "course" : course
}

print("\n===STUDENT RESULT===")

print("Name: ", student["name"])
print("Age: ", student["age"])
print("Course: ", student["course"])

average = (m1+m2+m3)/3
print("\nAverage: ", average)

if average >= 60:
  status = "Pass"
else:
  status = "Failed"
print("Status: ", status)

with open("student.txt", "w") as file:
    file.write("Name: " + student["name"] + "\n")
    file.write("Age: " + str(student["age"]) + "\n")
    file.write("Course: " + student["course"] + "\n")
    file.write("Average: " + str(average) + "\n")
    file.write("Status: " + status + "\n")

print("\nInformation saved successfully!")