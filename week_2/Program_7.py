# Creating a dictionary
student = {
    "name": "John",
    "age": 21,
    "course": "Computer Science"
}
print("Original Dictionary:", student)

# Accessing values
print("Student Name:", student["name"])
print("Student Age:", student.get("age"))

# Adding a new key-value pair
student["grade"] = "A"
print("After Adding Grade:", student)

# Updating existing value
student["age"] = 22
print("After Updating Age:", student)

# Removing a key-value pair
del student["course"]
print("After Removing Course:", student)

# Looping through dictionary
print("All Key-Value Pairs:")
for key, value in student.items():
    print(f"{key}: {value}")
