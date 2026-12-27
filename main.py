import csv
import json
from pathlib import Path

CSV_FILE = Path("students.csv")
JSON_FILE = Path("students.json")

def load_students():
    """Load student records from CSV first, or JSON if CSV is unavailable."""
    if CSV_FILE.exists():
        with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))
    if JSON_FILE.exists():
        with JSON_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    return []

def save_students(students):
    """Save the same student records in both CSV and JSON formats."""
    fields = ["student_id", "name", "department", "year", "email"]

    with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(students)

    with JSON_FILE.open("w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)

def display_students(students):
    if not students:
        print("\nNo student records found.")
        return
    print("\n--- Student Records ---")
    for student in students:
        print(
            f"ID: {student['student_id']} | Name: {student['name']} | "
            f"Department: {student['department']} | Year: {student['year']} | "
            f"Email: {student['email']}"
        )

def add_student(students):
    student_id = input("Enter student ID: ").strip()
    if not student_id:
        print("Student ID cannot be empty.")
        return
    if any(s["student_id"] == student_id for s in students):
        print("That student ID already exists.")
        return

    student = {
        "student_id": student_id,
        "name": input("Enter name: ").strip(),
        "department": input("Enter department: ").strip(),
        "year": input("Enter year: ").strip(),
        "email": input("Enter email: ").strip()
    }
    if not all(student.values()):
        print("All fields are required. Record was not added.")
        return
    students.append(student)
    save_students(students)
    print("Student added successfully.")

def search_student(students, student_id):
    return next((s for s in students if s["student_id"] == student_id), None)

def update_student(students):
    student_id = input("Enter the student ID to update: ").strip()
    student = search_student(students, student_id)
    if student is None:
        print("Student not found.")
        return

    print("Press Enter to keep the current value.")
    for field in ["name", "department", "year", "email"]:
        value = input(f"{field.title()} [{student[field]}]: ").strip()
        if value:
            student[field] = value
    save_students(students)
    print("Student updated successfully.")

def delete_student(students):
    student_id = input("Enter the student ID to delete: ").strip()
    student = search_student(students, student_id)
    if student is None:
        print("Student not found.")
        return
    students.remove(student)
    save_students(students)
    print("Student deleted successfully.")

def main():
    students = load_students()
    while True:
        print("\n===== Student Record Management System =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        try:
            if choice == "1":
                add_student(students)
            elif choice == "2":
                display_students(students)
            elif choice == "3":
                student_id = input("Enter student ID to search: ").strip()
                student = search_student(students, student_id)
                display_students([student] if student else [])
            elif choice == "4":
                update_student(students)
            elif choice == "5":
                delete_student(students)
            elif choice == "6":
                print("Thank you for using the system.")
                break
            else:
                print("Invalid choice. Please enter a number from 1 to 6.")
        except (OSError, csv.Error, json.JSONDecodeError) as error:
            print(f"File error: {error}")
        except Exception as error:
            print(f"Unexpected error: {error}")

if __name__ == "__main__":
    main()
