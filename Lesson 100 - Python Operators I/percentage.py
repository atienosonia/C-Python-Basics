# take marks as input from the user
print("Enter marks obtained in 4 subjects:")
math = int(input("Math: "))
english = int(input("English: "))
science = int(input("Science: "))
kiswahili = int(input("Kiswahili: "))

# let's calculate the total marks
sum = math + english + science + kiswahili
print("Total marks obtained:", sum)

percentage = (sum / 400) * 100
print("Percentage of marks obtained:", percentage)
