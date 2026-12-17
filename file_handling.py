from employee import Employee

FILE_NAME = "employees.txt"

def read_employees():

    employees = []

    try:

        with open(FILE_NAME, "r") as file:

            for line in file:
                data = line.strip().split("|")

                if len(data) != 6:
                    continue

                emp_id, name, dept = data[:3]

                basic, allowance, deductions = map(
                    float, data[3:]
                )

                emp = Employee(
                    emp_id, name, dept,
                    basic, allowance, deductions
                )

                employees.append(emp)

    except FileNotFoundError:
        pass

    return employees


def save_employees(employees):

    with open(FILE_NAME, "w") as file:

        for emp in employees:

            file.write(
                f"{emp.emp_id}|{emp.name}|{emp.department}|"
                f"{emp.basic}|{emp.allowance}|"
                f"{emp.deductions}\n"
            )


def append_employee(emp):

    with open(FILE_NAME, "a") as file:

        file.write(
            f"{emp.emp_id}|{emp.name}|{emp.department}|"
            f"{emp.basic}|{emp.allowance}|"
            f"{emp.deductions}\n"
        )
