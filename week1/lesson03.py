pizzas = 3
slices_per_pizza = 8
people = 5
price_per_pizza = 9

total_slices = pizzas * slices_per_pizza
slices_each = total_slices // people
slices_left_over = total_slices % people
total_cost = pizzas * price_per_pizza
cost_each = total_cost / people

print("=" * 20)
print("PIZZA PARTY")
print("=" * 20)
print("Total slices:", total_slices)
print("Slices each:", slices_each)
print("Slices left over:", slices_left_over)
print("Total cost:", total_cost)
print("Cost each:", cost_each)
print("=" * 20)