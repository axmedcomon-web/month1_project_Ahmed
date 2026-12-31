#  Name:Ahmed 

import csv
import statistics
from marks_tools import PASS_MARK, SUBJECTS, average, get_grade, is_valid_mark

STUDENTS_FILE = "students.csv"

def load_students():
    students = {}
    with open(STUDENTS_FILE, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            marks = []
            for subject in SUBJECTS:
                marks.append(int(row[subject]))
            students[row["name"]] = marks
    print("Loaded " + str(len(students)) + " students from " + STUDENTS_FILE)
    return students

def show_all(students):
    print("")
    number = 1
    for name in students:
        marks = students[name]
        avg = average(marks)
        grade = get_grade(avg)
        row = [str(number), name, str(marks[0]), str(marks[1]),
               str(marks[2]), str(avg), grade]
        print(*row, sep=" | ")
        number += 1

def add_student(students):
    name = input("Name: ").strip()
    if name == "":
        print("Name cannot be empty.")
        return
    if name in students:
        print(name + " is already registered.")
        return
    marks = []
    for subject in SUBJECTS:
        while True:
            text = input(subject + ": ").strip()
            if is_valid_mark(text):
                marks.append(int(text))
                break
            print("Invalid mark. Type a whole number from 0 to 100.")
    students[name] = marks
    with open(STUDENTS_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name, marks[0], marks[1], marks[2]])
    avg = average(marks)
    print(name + " added and saved. Average: " + str(avg))

def search(students):
    name = input("Name to search: ").strip()
    if name not in students:
        print(name + " not found.")
        return
    marks = students[name]
    for i in range(len(SUBJECTS)):
        subject = SUBJECTS[i]
        mark = marks[i]
        print(subject + " " + str(mark) + " " + get_grade(mark))
    avg = average(marks)
    grade = get_grade(avg)
    result = "PASS" if avg >= PASS_MARK else "FAIL"
    print("Average: " + str(avg) + " Grade: " + grade + " Result: " + result)

def build_summary(students):
    lines = []
    n = len(students)
    lines.append("Students: " + str(n))

    total_avgs = 0
    for name in students:
        total_avgs += average(students[name])
    class_avg = round(total_avgs / n, 1)
    lines.append("Class average: " + str(class_avg))

    top_name = None
    top_avg = -1
    for name in students:
        avg = average(students[name])
        if avg > top_avg:
            top_avg = avg
            top_name = name
    lines.append("Top student: " + top_name + " (" + str(top_avg) + ")")

    passed = []
    for name in students:
        if average(students[name]) >= PASS_MARK:
            passed.append(name)
    lines.append("Passed: " + str(len(passed)) + " " + str(passed))

    grade_counts = {}
    for name in students:
        g = get_grade(average(students[name]))
        grade_counts[g] = grade_counts.get(g, 0) + 1
    lines.append("Grades: " + str(grade_counts))

    maths_marks = []
    english_marks = []
    science_marks = []
    for name in students:
        maths_marks.append(students[name][0])
        english_marks.append(students[name][1])
        science_marks.append(students[name][2])
    maths_avg = round(statistics.mean(maths_marks), 1)
    english_avg = round(statistics.mean(english_marks), 1)
    science_avg = round(statistics.mean(science_marks), 1)
    lines.append("maths average: " + str(maths_avg)
                 + ", english average: " + str(english_avg)
                 + ", science average: " + str(science_avg))

    passed_maths = set()
    passed_english = set()
    for name in students:
        if students[name][0] >= PASS_MARK:
            passed_maths.add(name)
        if students[name][1] >= PASS_MARK:
            passed_english.add(name)
    both = sorted(passed_maths & passed_english)
    maths_not_english = sorted(passed_maths - passed_english)
    lines.append("Passed maths AND english: " + str(both))
    lines.append("Passed maths but NOT english: " + str(maths_not_english))

    return lines

def save_report(students):
    lines = build_summary(students)
    with open("report.txt", "w") as f:
        for line in lines:
            f.write(line + "\n")
    print("Report saved to report.txt")

def main():
    students = load_students()
    while True:
        print("")
        print("1. Show all")
        print("2. Add")
        print("3. Search")
        print("4. Summary")
        print("5. Save report")
        print("6. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            show_all(students)
        elif choice == "2":
            add_student(students)
        elif choice == "3":
            search(students)
        elif choice == "4":
            for line in build_summary(students):
                print(line)
        elif choice == "5":
            save_report(students)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Type 1 to 6.")



    main()