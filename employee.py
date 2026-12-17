class Employee:

    def __init__(self, emp_id, name, department,
                 basic, allowance, deductions):

        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.basic = basic
        self.allowance = allowance
        self.deductions = deductions


    def calculate_salary(self):

        return self.basic + self.allowance - self.deductions


    def display_employee(self):

        print("\nEmployee ID:", self.emp_id)
        print("Employee Name:", self.name)
        print("Department:", self.department)
        print("Basic Salary:", self.basic)
        print("Allowance:", self.allowance)
        print("Deductions:", self.deductions)
        print("Net Salary:", self.calculate_salary())
