price = float(input("Price (0 to finish): "))
item_count = 0
total = 0
while price != 0:
    total += price
    price = float(input("Price (0 to finish): "))
    item_count += 1
print(f"Items: {item_count}")
print(f"Total: £{total:.2f}")


