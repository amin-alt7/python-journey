prices = []
price = float(input("Price (0 to finish): "))

while price != 0:
    prices.append(price)
    price = float(input("Price (0 to finish): "))

if prices:
    cheapest = prices[0]
    expensive = 0
    total = 0
    for i in prices:
        total += i
        if i < cheapest:
            cheapest = i
        if i > 10:
            expensive += 1

    print(f"Items: {len(prices)}")
    print(f"Total: {total:.2f}")
    print(f"Cheapest: {cheapest:.2f}")
    print(f"Over 10: {expensive}")
else:
    print("There are no listed prices.")