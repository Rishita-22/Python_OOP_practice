class Employee:
    def __init__(self,n,r,a,sal):   # constructor   but in java and c++ constructor same as classname
        self.name=n# instance variable  object data 
        self.gender=r
        self.age=a 
        self.salary=sal
s1=Employee("muna","Male",20,2000) # object create  got where constrcutor 
print(s1.__dict__)  # { }
s2=Employee("rita","female",25,5000) # object create  got where constrcutor 
print(s2.__dict__)  # { }
