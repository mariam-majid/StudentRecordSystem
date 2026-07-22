from student import Student
from student_manager import StudentManager


def main():
    manager = StudentManager()

    while True:
        print("\n===== Student Record Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Generate Report")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                roll = input("Enter Roll Number: ")
                name = input("Enter Name: ")
                age = int(input("Enter Age: "))
                department = input("Enter Department: ")
                marks = float(input("Enter Marks: "))

                student = Student(roll, name, age, department, marks)
                manager.add_student(student)

            except ValueError:
                print("Invalid input! Age must be integer and marks must be number.")

        elif choice == "2":
            manager.view_students()

        elif choice == "3":
            roll = input("Enter Roll Number to search: ")
            manager.search_student(roll)

        elif choice == "4":
            roll = input("Enter Roll Number to update: ")
            manager.update_student(roll)

        elif choice == "5":
            roll = input("Enter Roll Number to delete: ")
            manager.delete_student(roll)

        elif choice == "6":
            manager.generate_report()

        elif choice == "7":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()