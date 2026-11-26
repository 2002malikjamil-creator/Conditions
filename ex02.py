# Exercise 2: Voting eligibility 
# Take a person’s age. At 18 or above, print “Eligible to vote”. Otherwise, print how many years are left.

age = int(input("Enter your age : "))

if age >=18:
    print("Eligible to vote")
else:
    yearsLeft = 18 - age
    print(f"{ yearsLeft} years are left to eligible for voting")