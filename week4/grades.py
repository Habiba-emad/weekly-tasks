import csv


def letter_grade(average):
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


with open("marks.csv", newline="", encoding="utf-8") as marks_file:
    students = csv.DictReader(marks_file)
    count = 0

    for student in students:
        average = (
            float(student["quiz"])
            + float(student["midterm"])
            + float(student["final"])
        ) / 3
        grade = letter_grade(average)
        print(f'{student["name"]}: average {average:.1f} - grade {grade}')
        count += 1

print(f"Students: {count}")
