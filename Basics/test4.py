class Student:
    def __init__(self,n,r):   # constructor   but in java and c++ constructor same as classname
        self.name=n# instance variable  object data 
        self.rollno=r
s1=Student("muna",1) # object create  got where constrcutor 
print(s1.__dict__)  # { }
s2=Student("kuna",2) # object create  got where constrcutor 
print(s2.__dict__)  # { }
