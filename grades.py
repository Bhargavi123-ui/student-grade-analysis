students = {
    "Ravi": [80, 75, 90],
    "Sita": [60, 65, 70],
    "Ram": [35, 40, 30],
}

def get_grade(avg):
    if avg >= 75:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 40:
        return "C"
    else:
        return "Fail"

for name, marks in students.items():
    total = sum(marks)
    avg = total / len(marks)
    print(name, "Total:", total, "Avg:", round(avg, 1), "Grade:", get_grade(avg))

topper = max(students, key=lambda n: sum(students[n]))
print("Topper:", topper)