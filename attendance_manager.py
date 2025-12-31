import json
import os
from datetime import datetime

class AttendanceManager:
    def __init__(self, employee_file='employees.json', attendance_file='attendance.json'):
        self.employee_file = employee_file
        self.attendance_file = attendance_file
        self.employees = self.load_json(employee_file)
        self.attendance = self.load_json(attendance_file)

    def load_json(self, file_name):
        if os.path.exists(file_name):
            with open(file_name, 'r') as f:
                return json.load(f)
        return {}

    def save_json(self, file_name, data):
        with open(file_name, 'w') as f:
            json.dump(data, f, indent=4)

    def add_employee(self, emp_id, name, department):
        if emp_id in self.employees:
            print("Employee ID already exists.")
            return
        self.employees[emp_id] = {
            "name": name,
            "department": department
        }
        self.save_json(self.employee_file, self.employees)
        print("Employee added successfully.")

    def mark_attendance(self, date, emp_id, status):
        if emp_id not in self.employees:
            print("Invalid employee ID.")
            return
        if date not in self.attendance:
            self.attendance[date] = {}
        self.attendance[date][emp_id] = status
        self.save_json(self.attendance_file, self.attendance)
        print("Attendance marked successfully.")

    def view_attendance_by_date(self, date):
        if date in self.attendance:
            print(f"Attendance on {date}:")
            for emp_id, status in self.attendance[date].items():
                name = self.employees.get(emp_id, {}).get("name", "Unknown")
                print(f"{emp_id} - {name} - {status}")
        else:
            print("No attendance records for this date.")

    def view_attendance_by_employee(self, emp_id):
        if emp_id not in self.employees:
            print("Invalid employee ID.")
            return
        print(f"Attendance for {emp_id} - {self.employees[emp_id]['name']}:")
        for date in sorted(self.attendance.keys()):
            status = self.attendance[date].get(emp_id)
            if status:
                print(f"{date}: {status}")

    def generate_monthly_report(self, emp_id, month, year):
        if emp_id not in self.employees:
            print("Invalid employee ID.")
            return

        present = absent = leave = total = 0

        for date_str, records in self.attendance.items():
            date = datetime.strptime(date_str, "%Y-%m-%d")
            if date.month == month and date.year == year:
                status = records.get(emp_id)
                if status:
                    total += 1
                    if status == "Present":
                        present += 1
                    elif status == "Absent":
                        absent += 1
                    elif status == "Leave":
                        leave += 1

        print(f"\nMonthly Report for {emp_id} - {self.employees[emp_id]['name']}")
        print(f"Month: {year}-{month:02}")
        print(f"Total Recorded Days: {total}")
        print(f"Present: {present}, Absent: {absent}, Leave: {leave}")

        if total > 0:
            percentage = (present / total) * 100
            print(f"Attendance Percentage: {percentage:.2f}%")
        else:
            print("No attendance recorded for this month.")
