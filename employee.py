class Employee:
    def __init__(self, emp_id, name, department):
        self.emp_id = emp_id
        self.name = name
        self.department = department

    def to_dict(self):
        return {
            "name": self.name,
            "department": self.department
        }
