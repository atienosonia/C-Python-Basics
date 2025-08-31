amount = int(input("Please enter the amount for withdrawal: "))

note_1 = amount // 100
note_2 = (amount % 100) // 50
note_3 = ((amount % 100) % 50) // 10


print("Number of 1000 notes:", note_1)
print("Number of 500 notes:", note_2)
print("Number of 100 notes:", note_3)