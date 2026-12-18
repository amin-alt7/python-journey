mark = int(input("Mark (-1 to finish): "))
marks = []
total = 0

while mark != -1:
    marks.append(mark)
    total += mark
    mark = int(input("Mark (-1 to finish): "))

if marks:
    highest = marks[0]
    lowest = marks[0]
    passes = 0
    for mark in marks:
        if mark > highest:
            highest = mark
        if mark < lowest:
            lowest = mark
        if mark >= 50:
            passes += 1

    print(f"Marks: {len(marks)}")
    print(f"Total: {total}")
    print(f"Average: {total / len(marks)}")
    print(f"Highest: {highest}")
    print(f"Lowest: {lowest}")
    print(f"Passes: {passes}")
else:
    print("There are no marks.")