def reads_mark():
    marks = []
    mark = int(input("Mark (-1 to finish): "))
    while mark != -1:
        marks.append(mark)
        mark = int(input("Mark (-1 to finish): "))
    return marks

def find_average(marks):
    total = 0
    for mark in marks:
        total += mark
    return total / len(marks)

def find_highest(marks):
    highest = marks[0]
    for mark in marks:
        if highest < mark:
            highest = mark
    return highest

def count_passes(marks):
    passes = 0
    for mark in marks:
        if mark >= 50:
            passes += 1
    return passes

def show_report(marks, average, highest, passes):
    print("=" * 20)
    print(f"Marks: {len(marks)}")
    print(f"Average: {average:.2f}")
    print(f"Highest: {highest}")
    print(f"Passed: {passes}")
    print("=" * 20)


marks = reads_mark()
if marks:
    average = find_average(marks)
    highest = find_highest(marks)
    passes = count_passes(marks)
    show_report(marks, average, highest, passes)
else:
    print("No marks entered.")