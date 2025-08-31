# Program to decide what Rohan should wear based on temperature

temperature = int(input("Enter the temperature in °C: "))

if temperature < 15:
    print("It's too cold. Rohan should wear a jacket and pullover.")
elif 15 <= temperature <= 25:
    print("The weather is pleasant. Rohan can wear light and soft clothes.")
else:
    print("It's hot outside. Rohan should wear very light clothes.")
