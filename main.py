from attendance_manager import AttendanceManager
from datetime import datetime

def menu():
    manager = AttendanceManager()

    while True:
        print("\n--- Employee Attendance Management System ---")
        print("1. Add Employee")
        print("2. Mark Attendance")
        print("3. View Attendance by Date")
        print("4. View Attendance by Employee")
        print("5. Generate Monthly Report")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            emp_id = input("Enter Employee ID: ")
            name = input("Enter Name: ")
            dept = input("Enter Department: ")
            manager.add_employee(emp_id, name, dept)

        elif choice == '2':
            date = input("Enter date (YYYY-MM-DD): ")
            emp_id = input("Enter Employee ID: ")
            status = input("Enter status (Present/Absent/Leave): ").capitalize()
            if status not in ["Present", "Absent", "Leave"]:
                print("Invalid status.")
                continue
            manager.mark_attendance(date, emp_id, status)

        elif choice == '3':
            date = input("Enter date (YYYY-MM-DD): ")
            manager.view_attendance_by_date(date)

        elif choice == '4':
            emp_id = input("Enter Employee ID: ")
            manager.view_attendance_by_employee(emp_id)

        elif choice == '5':
            emp_id = input("Enter Employee ID: ")
            try:
                month = int(input("Enter month (1-12): "))
                year = int(input("Enter year (YYYY): "))
                manager.generate_monthly_report(emp_id, month, year)
            except ValueError:
                print("Invalid input.")

        elif choice == '6':
            print("Exiting the system. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    menu()
