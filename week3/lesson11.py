marks = []
mark = int(input("Mark (-1 to finish): "))

while mark != -1:
    marks.append(mark)
    mark = int(input("Mark (-1 to finish): "))

index = 0 
total = 0
if marks:
    while index < len(marks):
        print(f"{index + 1}. {marks[index]}")
        total += marks[index]
        index += 1
    print(f"Total: {total}")
    print(f"Average: {total / len(marks):.2f}")
else:
    print("There is not mark in the list")