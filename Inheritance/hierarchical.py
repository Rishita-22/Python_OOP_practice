class Person:
	def __init__(self, name, age):
		self.name = name
		self.age = age 

	def display_person(self):
		print(f"Name: {self.name}, Age: {self.age}")

class Student(Person):
	def __init__(self, name, age, mark):
		super().__init__(name, age)
		self.mark = mark

	def display_student(self):
		self.display_person()
		print(f"Mark: {self.mark}")

class Employee(Person):
	def __init__(self, name, age, salary):
		super().__init__(name, age)
		self.salary = salary

	def display_Employee(self):
		self.display_person()
		print(f"Salary: {self.salary}")


s = Student("Rishita", 20, 98)
e = Employee("Anita", 35, 50000)

print("Student Details:")
s.display_student()

print("\nEmployee Details:")
e.display_emoployee()