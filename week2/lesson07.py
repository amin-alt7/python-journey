first_number = float(input("Enter a number: "))
operator = input("Choose an operator (+, -, *, /): ").strip()
second_number = float(input("Enter a second number: "))
operation = (f"{first_number} {operator} {second_number}")
operation_accepted = True

if operator == "+":
    result = first_number + second_number
elif operator == "-":
    result = first_number - second_number
elif operator == "*":
    result = first_number * second_number
elif operator == "/":
    result = first_number / second_number
else:
    print("Unknown operator")
    operation_accepted = False

if operation_accepted:
    print(f"{operation} = {result}")
