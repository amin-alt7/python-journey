def ticket_price(age):
    if age < 5:
        return 0
    elif age < 18:
        return 6.50
    elif age >= 65:
        return 7
    else:
        return 10

total = 0
group_size = int(input("How many people? "))
for individual in range(group_size):
    age = int(input("Age: "))
    ticket = ticket_price(age)
    print(f"Ticket: £{ticket:.2f}")
    total += ticket
print(f"Total: £{total:.2f}")