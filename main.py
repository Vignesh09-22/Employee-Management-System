from operations import (
    add_employee,
    view_employees,
    search_employee,
    update_employee,
    delete_employee,
    sort_employees
)

def main():
    while True:

        print("\n================================")
        print("    EMPLOYEE MANAGEMENT SYSTEM")
        print("================================")

        menu = {
            1: "Add Employee",
            2: "View Employees",
            3: "Search Employee",
            4: "Update Employee",
            5: "Delete Employee",
            6: "Sort Employees",
            7: "Exit"
        }

        for i in range(1, 8):
            print(i, ".", menu[i])

        try:

            choice = int(input("\nEnter Your Choice: "))

            if choice == 1:
                 add_employee()
            elif choice == 2:
               view_employees()
            elif choice == 3:
              search_employee()
            elif choice == 4:
              update_employee()
            elif choice == 5:
              delete_employee()
            elif choice == 6:
               sort_employees()
            elif choice == 7:
                print("\nThank You!")
                break
            else:
                print("Invalid Choice! Please Try Again.")

        except ValueError:

            print("Please Enter a Valid Number!")


# START THE PROGRAM

if __name__ == "__main__":

    main()
