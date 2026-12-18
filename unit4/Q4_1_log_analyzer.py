# Name: Anuj Kumar Singh
# ERP:RU-25-10250
# Unit: 4
# Question Number: 4.1
# Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime

sample_logs = [
    "2026-12-18 09:00:01 INFO Server started successfully",
    "2026-12-18 09:01:12 INFO User login successful",
    "2026-12-18 09:02:05 WARNING Disk space is getting low",
    "2026-12-18 09:03:20 ERROR Database connection failed",
    "2026-12-18 09:04:10 INFO Request processed successfully",
    "2026-12-18 09:05:15 INFO User logout successful",
    "2026-12-18 09:06:30 WARNING High memory usage detected",
    "2026-12-18 09:07:45 ERROR File not found",
    "2026-12-18 09:08:00 INFO Backup started",
    "2026-12-18 09:09:10 INFO Backup completed successfully",
    "2026-12-18 09:10:22 WARNING Slow response detected",
    "2026-12-18 09:11:35 ERROR Network connection timeout",
    "2026-12-18 09:12:40 INFO Server health check passed",
    "2026-12-18 09:13:50 INFO User login successful",
    "2026-12-18 09:14:05 WARNING CPU usage is high",
    "2026-12-18 09:15:15 ERROR Authentication failed",
    "2026-12-18 09:16:25 INFO Request processed successfully",
    "2026-12-18 09:17:30 INFO Cache cleared",
    "2026-12-18 09:18:45 WARNING Disk space is low",
    "2026-12-18 09:19:55 ERROR Service unavailable"
]

# Write mode: create sample server log.
with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(sample_logs) + "\n")

# Read mode: analyze log.
with open("server.log", "r", encoding="utf-8") as file:
    lines = file.readlines()

severity_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
word_counter = Counter()
for line in lines:
    parts = line.strip().split()
    if len(parts) >= 4 and parts[2] in severity_counts:
        severity_counts[parts[2]] += 1
    word_counter.update(word.lower().strip(".,:;!?") for word in parts[3:])

total_words = sum(len(line.split()) for line in lines)
total_characters = sum(len(line) for line in lines)
top_words = word_counter.most_common(5)

report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 35,
    f"Total lines: {len(lines)}",
    f"Total words: {total_words}",
    f"Total characters: {total_characters}",
    "",
    "Severity counts:"
]
for severity, count in severity_counts.items():
    report.append(f"{severity}: {count}")
report += ["", "Top 5 frequent message words:"]
report += [f"{word}: {count}" for word, count in top_words]

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

# Append mode: add an execution timestamp to audit file.
with open("audit.txt", "a", encoding="utf-8") as file:
    file.write(f"Analyzer executed at {datetime.now().isoformat(timespec='seconds')}\n")

print("\n".join(report))
print("\nGenerated: server.log, report.txt, audit.txt")
