# Exercise 2: Shopping Cart

# Store prices in a dictionary
prices = {
    "apple": 0.5,
    "bread": 2.25,
    "milk": 3.99,
    "eggs": 4.5
}

# 1. Create an empty shopping cart
cart = []

# 2. Ask the user for three items
for i in range(3):
    item = input("Enter an item: ").lower()

    # 3. Check if the item is available
    if item in prices:
        cart.append(item)
        print(item, "added to cart.")
    else:
        print("Not sold here")

# 4. Print the shopping cart
print("\nYour shopping cart:", cart)

# 5. Calculate the total price
total = 0

for item in cart:
    total = total + prices[item]

print("Total price: $", round(total, 2))

# 6. Apply 10% discount if total is more than $10
if total > 10:
    total = total * 0.9
    print("10% discount applied!")
    print("New total: $", round(total, 2))
else:
    print("No discount applied.")

# BONUS: Count apples
print("Number of apples:", cart.count("apple"))

# BONUS: Remove one item from the cart
if len(cart) > 0:
    cart.remove(cart[0])
    print("Cart after removing one item:", cart)
