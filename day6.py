# Loop in dictionary
student = {
    "name": "Hilary",
    "age": 20,
    "course": "Information Security"
}

for key, value in student.items():
    print(key, ":", value)

# Exercise 1
food = ["pizza", "dumpling", "coffee", "sushi", "salad"]
print(food[0])
print(food[4])
print(len(food))

# Exercise 2
list = ["python", "java", "c++"]
list.append("javascript")
list[1] = "php"
list.remove("c++")
print(list)

# Exercise 3
country = ("malaysia", "korea", "japan")
print(country[1])
country[0] = "SG" # cannot change value

# Exercise 4
set = {10, 20, 30, 20, 10, 40}
print(set)
set.add(50)
set.remove(30)
print(set)

# Exercise 5
student = {
  "name" : "Hilary",
  "age" : 20,
  "course" : "IT"
}
print(student["name"])
print(student["course"])
student["age"] = 21
student["country"] = "malaysia"
print(student)

# Exercise 6
names = ["Minnie", "Miyeon", "Soyeon", "Wugi", "Shuhua"]
for name in names:
  print(name)


