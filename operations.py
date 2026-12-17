from employee import Employee

from file_handling import (
    read_employees,
    save_employees,
    append_employee
)
from custom_errors import (
    DuplicateEmployeeError,
    EmployeeNotFoundError
)

def add_employee():

    try:

        employees = read_employees()
        emp_id = input("Enter Employee ID: ")
        assert emp_id != "", "Employee ID cannot be empty"

        for emp in employees:
            if emp.emp_id == emp_id:
                raise DuplicateEmployeeError(
                    "Employee ID already exists!"
                )

        name = input("Enter Employee Name: ")
        department = input("Enter Department: ")

        basic, allowance, deductions = map(
            float,
            [
                input("Enter Basic Salary: "),
                input("Enter Allowance: "),
                input("Enter Deductions: ")
            ]
        )

        if min(basic, allowance, deductions) < 0:
            raise ValueError("Salary cannot be negative")

        emp = Employee(
            emp_id, name, department,
            basic, allowance, deductions
        )

        append_employee(emp)

        print("\nEmployee Added Successfully!")

        emp.display_employee()

    except (ValueError, AssertionError,
            DuplicateEmployeeError) as e:

        print("Error:", e)

    except OSError as e:

        print("File Error:", e)


def view_employees():

    employees = read_employees()

    if len(employees) == 0:
        print("\nNo Employee Records Found!")
        return
    print("\n----- EMPLOYEE DETAILS -----")

    for emp in employees:

        emp.display_employee()


def search_employee():

    employees = read_employees()

    emp_id = input("Enter Employee ID to Search: ")

    try:

        for emp in employees:
            if emp.emp_id == emp_id:
                print("\nEmployee Found!")

                emp.display_employee()

                return

        raise EmployeeNotFoundError("Employee Not Found!")

    except EmployeeNotFoundError as e:

        print("Error:", e)


def update_employee():

    employees = read_employees()

    emp_id = input("Enter Employee ID to Update: ")

    found = False

    try:

        for emp in employees:

            if emp.emp_id == emp_id:

                found = True

                name = input("Enter New Name: ")
                department = input("Enter New Department: ")

                basic, allowance, deductions = map(
                    float,
                    [
                        input("Enter New Basic Salary: "),
                        input("Enter New Allowance: "),
                        input("Enter New Deductions: ")
                    ]
                )

                if min(basic, allowance, deductions) < 0:
                    raise ValueError("Salary cannot be negative")

                emp.name = name
                emp.department = department
                emp.basic = basic
                emp.allowance = allowance
                emp.deductions = deductions

                break

        if not found:

            raise EmployeeNotFoundError("Employee Not Found!")

        save_employees(employees)

        print("\nEmployee Updated Successfully!")

    except (ValueError, EmployeeNotFoundError) as e:

        print("Error:", e)

    except OSError as e:

        print("File Error:", e)


def delete_employee():

    employees = read_employees()

    emp_id = input("Enter Employee ID to Delete: ")

    new_employees = []

    found = False

    for emp in employees:

        if emp.emp_id == emp_id:

            found = True

            continue

        new_employees.append(emp)

    try:

        if not found:

            raise EmployeeNotFoundError("Employee Not Found!")

        save_employees(new_employees)

        print("\nEmployee Deleted Successfully!")

    except EmployeeNotFoundError as e:

        print("Error:", e)

    except OSError as e:

        print("File Error:", e)


def sort_employees():

    employees = read_employees()

    employees.sort(
        key=lambda emp: emp.calculate_salary()
    )

    print("\n----- SORTED EMPLOYEE DETAILS -----")

    for emp in employees:

        emp.display_employee()
