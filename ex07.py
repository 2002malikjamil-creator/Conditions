# Exercise 7: Shop discount
#  Take the bill amount and print the discount and the final amount.
#  Bill (Rs) Discount 5000 or more 10% 2000 to 4999 5% Below 2000 None

bill = float(input("Enter bill amount: "))

if bill >= 5000:
    discount = bill * 0.10
elif bill >= 2000:
    discount = bill * 0.05
else:
    discount = 0

print("Discount:", discount)
print("Pay:", bill - discount)