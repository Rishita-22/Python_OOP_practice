class Student:
    def __init__(self):   # constructor   but in java and c++ constructor same as classname
        self.name="muna" # instance variable  object data 
        self.rollno=1
s1=Student() # object create  got where constrcutor 
print(s1.__dict__)  # { }
s2=Student() # object create  got where constrcutor 
print(s2.__dict__)  # { }
