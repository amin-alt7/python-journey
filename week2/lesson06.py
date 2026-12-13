budget = float(input("How much money do you have?: "))
price = float(input("Enter the price of the item you want: "))
can_afford = budget >= price
print(f"Money: £{budget} | Price: £{price} | Can afford: {can_afford}")