import csv
import random

rows = 15000

header = ["study_hours", "mobile_hours", "sleep_hours", "attendance", "focus"]

def determine_focus(study, mobile, sleep, attendance):
    if mobile <= 2 and sleep >= 7 and study >= 5 and attendance >= 80:
        return "High"
    elif mobile <= 4 and sleep >= 6 and study >= 4 and attendance >= 70:
        return "Medium"
    else:
        return "Low"

with open("data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(header)

    for _ in range(rows):
        study_hours = random.randint(1, 9)
        mobile_hours = random.randint(0, 8)
        sleep_hours = random.randint(4, 9)
        attendance = random.randint(45, 100)

        focus = determine_focus(
            study_hours, mobile_hours, sleep_hours, attendance
        )

        writer.writerow([
            study_hours,
            mobile_hours,
            sleep_hours,
            attendance,
            focus
        ])

print("✅ study_focus.csv with 5000 rows created successfully!")
