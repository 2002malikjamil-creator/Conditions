# Exercise 5: Weather advice
# Take the temperature in °C and print the advice.

temp = int(input("Enter the temperature"))
if temp > 10:
    print("Cold, wear a jacket")
elif temp > 25:
    print("Pleasant")
elif temp > 35:
    print("Warm")
else:
    print("Very hot, stay hydrated")