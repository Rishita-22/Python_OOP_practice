import pickle
import os

class Employee:
    def __init__(self, emp_id, name, salary, address):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary
        self.address = address

    def display(self):
        print(f"ID: {self.emp_id}")
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")
        print(f"Address: {self.address}")
        

filename = "employees.dat"

def add_employee():
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Name: ")
    salary = input("Enter Salary: ")
    address = input("Enter Address: ")
    emp = Employee(emp_id, name, salary, address)
    
    with open(filename, "ab") as f:
        pickle.dump(emp, f)
    print("Employee added successfully!\n")


def view_employees():
    if not os.path.exists(filename):
        print("No employees found!\n")
        return
    print("\nAll Employees:")
    with open(filename, "rb") as f:
        try:
            while True:
                emp = pickle.load(f)
                emp.display()
        except EOFError:
            pass


def edit_employee():
    if not os.path.exists(filename):
        print("No employees to edit!\n")
        return
    emp_id = input("Enter Employee ID to edit: ")
    employees = []
    found = False
    
    with open(filename, "rb") as f:
        try:
            while True:
                emp = pickle.load(f)
                if emp.emp_id == emp_id:
                    print("Enter new details:")
                    emp.name = input("Enter Name: ")
                    emp.salary = input("Enter Salary: ")
                    emp.address = input("Enter Address: ")
                    found = True
                employees.append(emp)
        except EOFError:
            pass
    
    with open(filename, "wb") as f:
        for emp in employees:
            pickle.dump(emp, f)
    if found:
        print("Employee updated successfully!\n")
    else:
        print("Employee ID not found!\n")

def delete_employee():
    if not os.path.exists(filename):
        print("No employees to delete!\n")
        return
    emp_id = input("Enter Employee ID to delete: ")
    employees = []
    found = False
   
    with open(filename, "rb") as f:
        try:
            while True:
                emp = pickle.load(f)
                if emp.emp_id != emp_id:
                    employees.append(emp)
                else:
                    found = True
        except EOFError:
            pass
    
    with open(filename, "wb") as f:
        for emp in employees:
            pickle.dump(emp, f)
    if found:
        print("Employee deleted successfully!\n")
    else:
        print("Employee ID not found!\n")


def main():
    while True:
        print("====== Employee Management System ======")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Edit Employee")
        print("4. Delete Employee")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")
        
        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            edit_employee()
        elif choice == "4":
            delete_employee()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Please try again.\n")

if __name__ == "__main__":
    main()
