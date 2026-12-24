def add_price(prices, price):
    prices.append(price)

def basket_total(prices):
    total = 0
    for price in prices:
        total += price
    return total

def apply_discount(total):
    if total > 20:
        total = total - (total * 0.1)
    return total

prices = []
price = float(input("Price (0 to finish): "))
while price != 0:
    add_price(prices, price) 
    price = float(input("Price (0 to finish): "))

total = basket_total(prices)
print(f"Items: {len(prices)}")
print(f"Total: £{total:.2f}")
print(f"To pay: £{apply_discount(total):.2f}")