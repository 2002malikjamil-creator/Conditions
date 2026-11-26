# Exercise 11: University admission 
# A student is eligible if (Matric 60% or above and Inter 50% or above), or Entry test 70 or above. Take all three and print Eligible or Not eligible.

matric = int(input("Enter Matric marks: "))
inter = int(input("Enter Inter marks: "))
test = int(input("Enter entry test marks: "))

if (matric >= 60 and inter >= 50) or test >= 70:
    print("Eligible")
else:
    print("Not eligible")