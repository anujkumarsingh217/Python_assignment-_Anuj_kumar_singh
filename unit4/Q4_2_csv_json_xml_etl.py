# Name: Anuj Kumar Singh
# ERP:RU-25-10250
# Unit: 4
# Question Number: 4.2
# Structured Data ETL Pipeline (CSV -> JSON & XML)

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from html import escape

csv_file = "students.csv"
records = [
    {"ID": 101, "Name": "Aarav", "Branch": "CSE", "Score": 88, "Status": "Pass"},
    {"ID": 102, "Name": "Diya", "Branch": "IT", "Score": 76, "Status": "Pass"},
    {"ID": 103, "Name": "Kabir", "Branch": "CSE", "Score": 92, "Status": "Pass"},
    {"ID": 104, "Name": "Meera", "Branch": "ECE", "Score": 64, "Status": "Pass"},
    {"ID": 105, "Name": "Ishaan", "Branch": "IT", "Score": 35, "Status": "Fail"},
    {"ID": 106, "Name": "Anaya", "Branch": "CSE", "Score": 81, "Status": "Pass"},
    {"ID": 107, "Name": "Reyansh", "Branch": "ECE", "Score": 58, "Status": "Pass"},
    {"ID": 108, "Name": "Sara", "Branch": "IT", "Score": 95, "Status": "Pass"},
    {"ID": 109, "Name": "Vivaan", "Branch": "CSE", "Score": 42, "Status": "Pass"},
    {"ID": 110, "Name": "Aditi", "Branch": "ECE", "Score": 29, "Status": "Fail"}
]

# Create the source CSV file.
with open(csv_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=records[0].keys())
    writer.writeheader()
    writer.writerows(records)

# Read CSV and convert numeric fields.
with open(csv_file, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    data = [
        {"ID": int(row["ID"]), "Name": row["Name"], "Branch": row["Branch"],
         "Score": float(row["Score"]), "Status": row["Status"]}
        for row in reader
    ]

scores = [row["Score"] for row in data]
print("Total records:", len(data))
print("Mean score:", round(statistics.mean(scores), 2))
print("Minimum score:", min(scores))
print("Maximum score:", max(scores))

print("\nCount per branch:")
branch_counts = {}
for row in data:
    branch_counts[row["Branch"]] = branch_counts.get(row["Branch"], 0) + 1
for branch, count in branch_counts.items():
    print(branch, ":", count)

threshold = float(input("\nEnter minimum score threshold (0-100): "))
filtered = [row for row in data if row["Score"] >= threshold]

with open("cleaned_students.json", "w", encoding="utf-8") as file:
    json.dump(filtered, file, indent=4)

root = ET.Element("Students")
for row in filtered:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.ElementTree(root).write("cleaned_students.xml", encoding="utf-8", xml_declaration=True)

html_rows = "\n".join(
    "<tr>" + "".join(f"<td>{escape(str(value))}</td>" for value in row.values()) + "</tr>"
    for row in filtered
)
html_content = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Student ETL Report</title>
<style>
body {{ font-family: Arial, sans-serif; margin: 30px; }}
table {{ border-collapse: collapse; width: 100%; }}
th, td {{ border: 1px solid #999; padding: 9px; text-align: left; }}
th {{ background: #dce8f5; }}
tr:nth-child(even) {{ background: #f2f2f2; }}
</style>
</head>
<body>
<h2>Filtered Student Records (Score >= {threshold})</h2>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{html_rows}
</table>
</body>
</html>"""

with open("student_report.html", "w", encoding="utf-8") as file:
    file.write(html_content)

print(f"\nFiltered records (score >= {threshold}):", len(filtered))
print("Generated: students.csv, cleaned_students.json, cleaned_students.xml, student_report.html")
