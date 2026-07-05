class Person:
	def __init__(self,name,age):
		self.name = name
		self.age = age

	def display_person(self):
		print(f"Name: {self.name}, Age: {self.age}")

class Student(Person):
	def __init__(self, name, age, student_id):
		super().__init__(name, age)
		self.student_id = student_id

	def display_student(self):
		self.display_person()
		print(f"Student ID: {self.student_id}")

class EngineeringStudent(Student):
	def __init__(self, name, age, student_id, mark):
		super().__init__(name, age, student_id)
		self.mark = mark

	def display_engineering_student(self):
		self.display_student()
		print(f"Mark: {self.mark}")


eng_stud = EngineeringStudent("Rishita", 20 ,"OT2244" , 98)
eng_stud.display_engineering_student()
