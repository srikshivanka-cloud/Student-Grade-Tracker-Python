"""
Student Grade Tracker

This program analyzes student performance using data stored in a text file.
Each line of the file contains:

    StudentName, Mark1, Mark2, Mark3, ...

The program calculates:
- Total marks
- Number of subjects
- Average marks
- GPA
- Performance category

This program demonstrates file I/O, loops, conditions, functions,
and use of dictionaries and lists.
"""

import sys

INPUT_FILE = "grade_input.txt"
OUTPUT_FILE = "grade_output.txt"

students = {}

# -------------------- FUNCTIONS --------------------

def parse_line(line):
    parts = [p.strip() for p in line.split(",")]

    if len(parts) < 2:
        raise ValueError("Invalid format")

    name = parts[0]
    marks = list(map(float, parts[1:]))

    return name, marks


def add_record(name, marks):
    if name not in students:
        students[name] = []

    students[name].append(marks)


def compute_stats(records):
    subjects = len(records[0])
    total_marks = sum(sum(r) for r in records)
    total_entries = sum(len(r) for r in records)

    average = total_marks / total_entries if total_entries > 0 else 0

   
    if average >= 90:
        category = "Excellent"
        gpa = 4.0
    elif average >= 80:
        category = "Very Good"
        gpa = 3.7
    elif average >= 70:
        category = "Good"
        gpa = 3.0
    elif average >= 60:
        category = "Average"
        gpa = 2.0
    else:
        category = "Poor"
        gpa = 0.0

    return {
        "subjects": subjects,
        "total": total_marks,
        "average": average,
        "gpa": gpa,
        "category": category
    }


def build_all_stats():
    stats = {}

    for name in students:
        stats[name] = compute_stats(students[name])

    return stats


def print_student(name, stat):
    print(f"{name}: Total={stat['total']}, Subjects={stat['subjects']}, "
          f"Avg={stat['average']:.2f}, GPA={stat['gpa']}, "
          f"Category={stat['category']}")


def write_report(stats):
    with open(OUTPUT_FILE, "w") as f:
        f.write("Student Grade Report\n\n")

        for name in stats:
            stat = stats[name]
            f.write(f"{name}: Total={stat['total']}, Subjects={stat['subjects']}, "
                    f"Avg={stat['average']:.2f}, GPA={stat['gpa']}, "
                    f"Category={stat['category']}\n")

    print("Report saved to file.")


def load_file():
    try:
        with open(INPUT_FILE, "r") as f:
            for line in f:
                if line.strip() == "":
                    continue

                try:
                    name, marks = parse_line(line)
                    add_record(name, marks)
                except:
                    print("Skipping invalid line:", line.strip())

    except FileNotFoundError:
        print("Input file not found.")
        sys.exit()


def menu(stats):
    while True:
        print("\nMenu")
        print("1 - Show all students")
        print("2 - Show top student by total")
        print("3 - Search student")
        print("4 - Save report")
        print("5 - Quit")

        choice = input("Enter choice: ")

        if choice == "1":
            for name in stats:
                print_student(name, stats[name])

        elif choice == "2":
            sorted_students = sorted(stats.items(),
                                     key=lambda x: x[1]["total"],
                                     reverse=True)

            print("\nTop Students:")
            for i in range(min(5, len(sorted_students))):
                name, stat = sorted_students[i]
                print(f"{i+1}. {name} - {stat['total']} marks")

        elif choice == "3":
            name = input("Enter student name: ")
            if name in stats:
                print_student(name, stats[name])
            else:
                print("Student not found")

        elif choice == "4":
            write_report(stats)

        elif choice == "5":
            print("Goodbye")
            break

        else:
            print("Invalid choice")


# -------------------- MAIN --------------------

def main():
    print("Student Grade Tracker")

    load_file()
    stats = build_all_stats()

    if len(stats) == 0:
        print("No data found.")
        return

    menu(stats)


if __name__ == "__main__":
    main()