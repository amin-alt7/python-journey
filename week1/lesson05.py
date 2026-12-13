bill_amount = float(input("Bill amount: "))
tip_percentage = int(input("Tip percent: "))
people = int(input("Number of people: "))

tip = (tip_percentage / 100) * bill_amount
total = bill_amount + tip
each_person_pay = total / people

print("=" * 20)
print("TIP CALCULATOR")
print("=" * 20)
print(f"Bill: {bill_amount}")
print(f"Tip ({tip_percentage}%): {tip}")
print(f"Total: {total}")
print(f"Each person pays: {each_person_pay}")
print("=" * 20)