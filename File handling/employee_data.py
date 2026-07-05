import pickle

class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def display(self):
        print(f"ID: {self.emp_id}, Name: {self.name}, Salary: {self.salary}")

emp1 = Employee(101, "Rishita", 50000)


with open("employee.dat", "wb") as file:  
    pickle.dump(emp1, file)

print("Employee object saved to file successfully!")


with open("employee.dat", "rb") as file:  
    emp_from_file = pickle.load(file)

emp_from_file.display()