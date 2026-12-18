# Name: Anuj Kumar Singh
# ERP:RU-25-10250
# Unit: 1
# Question Number: 1.3
# Immutable Student Gradebook Analytics

def get_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"


n = int(input("Enter number of students: "))
students = []

for i in range(n):
    print(f"\nStudent {i + 1}")
    roll_no = input("Enter roll number: ")
    name = input("Enter name: ")
    marks = tuple(float(input(f"Enter marks in subject {j + 1} (out of 100): ")) for j in range(4))
    students.append((roll_no, name, marks))

# Convert list to the required nested tuple.
students = tuple(students)
results = []

print("\n--- STUDENT GRADEBOOK ---")
for roll_no, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    grade = get_grade(percentage)
    results.append((name, total, percentage, grade))
    print(f"{roll_no:10} {name:20} Total: {total:6.1f}  Percentage: {percentage:6.2f}%  Grade: {grade}")

topper = max(results, key=lambda item: item[2])
lowest = min(results, key=lambda item: item[2])
print("\nClass topper:", topper[0], f"({topper[2]:.2f}%)")
print("Lowest scorer:", lowest[0], f"({lowest[2]:.2f}%)")

subject_averages = []
for subject_index in range(4):
    average = sum(student[2][subject_index] for student in students) / n
    subject_averages.append(average)
print("Subject-wise averages:", tuple(round(x, 2) for x in subject_averages))

passed_all = sum(all(mark >= 40 for mark in student[2]) for student in students)
print("Students passing all subjects:", passed_all)

ranked_names = tuple(item[0] for item in sorted(results, key=lambda item: item[2], reverse=True))
print("Ranked student names:", ranked_names)
