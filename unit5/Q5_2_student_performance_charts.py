# Name: Anuj Kumar Singh
# ERP:RU-25-10250
# Unit: 5
# Question Number: 5.2
# Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

students = [
    ("Aarav", 85, 78, 92, 88, 81),
    ("Diya", 91, 89, 95, 90, 94),
    ("Kabir", 72, 68, 75, 70, 73),
    ("Meera", 64, 71, 69, 66, 70),
    ("Ishaan", 48, 52, 45, 50, 55),
    ("Anaya", 96, 93, 98, 95, 97),
    ("Reyansh", 82, 80, 77, 85, 83),
    ("Sara", 38, 42, 35, 40, 45),
    ("Vivaan", 74, 76, 72, 78, 70),
    ("Aditi", 88, 84, 86, 90, 87),
    ("Arjun", 56, 60, 58, 62, 55),
    ("Myra", 93, 95, 91, 94, 92),
    ("Krishna", 67, 65, 70, 68, 72),
    ("Ira", 79, 82, 80, 77, 81),
    ("Dev", 44, 48, 50, 46, 42),
    ("Riya", 89, 91, 87, 90, 88),
    ("Atharv", 61, 63, 59, 65, 60),
    ("Kiara", 98, 97, 96, 99, 95),
    ("Dhruv", 53, 57, 55, 52, 58),
    ("Saanvi", 76, 73, 79, 75, 78),
]

columns = ["Name", "Python", "Maths", "Statistics", "AI_ML", "DBMS"]
df = pd.DataFrame(students, columns=columns)
subjects = columns[1:]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)


def grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)

print("--- STUDENT PERFORMANCE ---")
print(df.to_string(index=False))
print("\nSubject averages:\n", averages.round(2))
print("\nGrade distribution:\n", grade_counts)

# 1. Grouped bar chart: subject average marks.
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(subjects, averages.values, label="Average marks")
ax.set_title("Average Marks by Subject")
ax.set_xlabel("Subjects")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 110)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1,
            f"{bar.get_height():.1f}", ha="center")
fig.tight_layout()
fig.savefig("subject_average_bar.png", dpi=300)
plt.close(fig)

# 2. Pie chart: percentage grade distribution; explode the largest slice.
fig, ax = plt.subplots(figsize=(7, 6))
explode = [0.1 if count == grade_counts.max() and count > 0 else 0 for count in grade_counts]
ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
       startangle=90, explode=explode)
ax.set_title("Student Grade Distribution")
ax.legend(grade_counts.index, title="Grades", loc="best")
fig.tight_layout()
fig.savefig("grade_distribution_pie.png", dpi=300)
plt.close(fig)

# 3. Histogram: overall percentages.
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Overall Percentage")
ax.set_ylabel("Number of Students")
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("overall_percentage_histogram.png", dpi=300)
plt.close(fig)

print("\nSaved high-DPI charts:")
print("subject_average_bar.png")
print("grade_distribution_pie.png")
print("overall_percentage_histogram.png")
