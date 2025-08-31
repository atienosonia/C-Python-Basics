# assign different variables
name = "Penguin"
age = 15
is_student = True
weight = 38.5

print("Name:", name)
print("Data type of name:", type(name))

print("Age:", age)
print("Data type of age:", type(age))

print("Is Student:", is_student)
print("Data type of is_student:", type(is_student))

print("Weight:", weight)
print("Data type of weight:", type(weight))

# typecasting to convert the datatype of variables
print("\nAfter Typecasting:")

age = str(age)  # converting integer to string
print("Age:", age)
print("Data type of age:", type(age))

weight = int(weight)  # converting float to integer
print("Weight:", weight)
print("Data type of weight:", type(weight))