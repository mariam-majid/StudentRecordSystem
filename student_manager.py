import json
from datetime import datetime
from student import Student


class StudentManager:
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = self.load_students()

    def load_students(self):
        try:
            with open(self.filename, "r") as file:
                return json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def save_students(self):
        with open(self.filename, "w") as file:
            json.dump(self.students, file, indent=4)

    def add_student(self, student):
        for s in self.students:
            if s["roll_number"] == student.roll_number:
                print("Roll number already exists!")
                return

        self.students.append(student.to_dict())
        self.save_students()
        print("Student added successfully!")

    def view_students(self):
        if not self.students:
            print("No student records found.")
            return

        print("\nAll Student Records")
        print("-" * 50)

        for s in self.students:
            print(f"Roll No: {s['roll_number']}")
            print(f"Name: {s['name']}")
            print(f"Age: {s['age']}")
            print(f"Department: {s['department']}")
            print(f"Marks: {s['marks']}")
            print("-" * 50)

    def search_student(self, roll_number):
        for s in self.students:
            if s["roll_number"] == roll_number:
                print("\nStudent Found")
                print(f"Roll No: {s['roll_number']}")
                print(f"Name: {s['name']}")
                print(f"Age: {s['age']}")
                print(f"Department: {s['department']}")
                print(f"Marks: {s['marks']}")
                return

        print("Student not found!")

    def update_student(self, roll_number):
        for s in self.students:
            if s["roll_number"] == roll_number:
                print("Leave blank to keep old value")

                name = input(f"Enter new name ({s['name']}): ")
                age = input(f"Enter new age ({s['age']}): ")
                department = input(f"Enter new department ({s['department']}): ")
                marks = input(f"Enter new marks ({s['marks']}): ")

                if name:
                    s["name"] = name
                if age:
                    s["age"] = int(age)
                if department:
                    s["department"] = department
                if marks:
                    s["marks"] = float(marks)

                self.save_students()
                print("Student updated successfully!")
                return

        print("Student not found!")

    def delete_student(self, roll_number):
        for s in self.students:
            if s["roll_number"] == roll_number:
                self.students.remove(s)
                self.save_students()
                print("Student deleted successfully!")
                return

        print("Student not found!")

    def generate_report(self):
        total_students = len(self.students)

        department_count = {}
        for s in self.students:
            dept = s["department"]
            department_count[dept] = department_count.get(dept, 0) + 1

        highest_student = max(self.students, key=lambda x: x["marks"], default=None)

        report = "Student Summary Report\n"
        report += "=" * 40 + "\n\n"
        report += f"Total number of students: {total_students}\n\n"

        report += "Students by Department:\n"
        for dept, count in department_count.items():
            report += f"- {dept}: {count}\n"

        report += "\nHighest Scoring Student:\n"
        if highest_student:
            report += f"Name: {highest_student['name']}\n"
            report += f"Roll Number: {highest_student['roll_number']}\n"
            report += f"Marks: {highest_student['marks']}\n"

        report += f"\nReport generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"

        with open("report.txt", "w") as file:
            file.write(report)

        print("Report generated successfully and saved as report.txt")