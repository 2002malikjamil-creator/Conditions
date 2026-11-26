# Exercise 10: Mobile package 
# Take the balance and the package price. If the balance is enough, print “Package activated” and the remaining balance. Otherwise, print how much more is needed.

balance = int(input("Enter balance: "))
price = int(input("Enter package price: "))

if balance >= price:
    print("Package activated")
    print("Remaining balance:", balance - price)
else:
    print("Insufficient balance, need Rs", price - balance, "more")