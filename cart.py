# Shopping cart program

foods = []
prices = []

while True:
    food = input("Enter a food to buy (q to quit): ").strip()
    if food.lower() == "q":
        break
    if not food:
        print("Item name can't be empty. Try again.")
        continue

    # get a valid price
    while True:
        price_str = input(f"Enter the price of {food}: $").strip()
        try:
            price = float(price_str)
            if price < 0:
                print("Price can't be negative. Try again.")
                continue
            break
        except ValueError:
            print("Please type a number, e.g., 12.50")

    foods.append(food)
    prices.append(price)

print("\n----- YOUR CART -----")
if not foods:
    print("(Cart is empty)")
else:
    for item, price in zip(foods, prices):
        print(f"{item:20} ${price:,.2f}")
    print("-" * 28)
    total = sum(prices)
    print(f"Your total is: ${total:,.2f}")