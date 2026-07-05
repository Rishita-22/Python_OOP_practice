class Student:
    clg=iter
    pass
s=Student()
print(s.__dict__)
s.name="muna"
s.rollno=1
print(s.__dict__)
s.mark=90
print(s.__dict__)
s1=Student()
print(s1.__dict__)
print(Student.__dict__)