# Exercise 4: Divisible by 5 and 11
# Check whether a number is divisible by both 5 and 11. Use % and and.

number = int(input("Enter the number : "))
if number  % 5== 0 and number % 11 == 0 :
 print("Number is divisible by both 5 and 11")
else:
 print("Number is not divisible by both 5 and 11")