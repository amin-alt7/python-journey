prices = []
price = float(input("Price (0 to finish): "))

while price != 0:
    prices.append(price)
    price = float(input("Price (0 to finish): "))

if prices:
    cheapest = prices[0]
    expensive = 0
    total = 0
    for price in prices:
        total += price
        if price < cheapest:
            cheapest = price
        if price > 10:
            expensive += 1

    print(f"Items: {len(prices)}")
    print(f"Total: {total:.2f}")
    print(f"Cheapest: {cheapest:.2f}")
    print(f"Over 10: {expensive}")
else:
    print("There are no listed prices.")