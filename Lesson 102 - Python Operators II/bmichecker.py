height = float(input("Enter your height in cm: "))
weight = float(input("Enter your weight in kg: "))

BMI = weight / (height/100) ** 2

print("Your BMI is:", BMI)

if BMI < 18.5:
    print("You are underweight")
elif BMI >= 18.5 and BMI < 24.9:
    print("You have a healthy")
elif BMI >= 25 and BMI < 29.9:
    print("You are overweight")
elif BMI >= 34.9 and BMI < 39.9:
    print("You have obesity class 1")
else:
    print("You have obesity class 2")