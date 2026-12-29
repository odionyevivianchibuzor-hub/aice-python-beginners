#Practicing Arithmetic Operators

#Product Sales Information
product_name = "Rice"
price_per_bag = 85000
quantity_purchased = 5
amount_paid = 500000

#Addition(+)
total_cost = price_per_bag + amount_paid

print("Addition (+):", total_cost)
print(f"Total Cost of Rice (+): NGN{total_cost}")

#Subtraction
balance = amount_paid - (price_per_bag * quantity_purchased)

print("subtraction (-):",balance)
print(f" Balance of Rice Purchased (-): NGN{balance}")

#Multiplication
total_cost = price_per_bag * quantity_purchased

print("multiplication (*):", total_cost)

#Division
average_cost = total_cost / quantity_purchased
print("Division (/):", average_cost)

#Floor Division
whole_bags = amount_paid // price_per_bag
print(" Whole Bags (//):", whole_bags)

#Modulus
remainder = amount_paid % price_per_bag

print(" Remainder (%):", remainder)

#Exponentiation

squared_price = price_per_bag **3
print(" Squared Price (**):", squared_price)

