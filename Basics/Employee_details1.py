class Employee:
    def __init__(self,n,r,a,sal):   # constructor   but in java and c++ constructor same as classname
        self.name=n# instance variable  object data 
        self.gender=r
        self.age=a 
        self.salary=sal
    def show(self):
        print("employee name=",self.name)
        print("employee gender=",self.gender)
        print("employee age=",self.age)
        print("employee salary=",self.salary)

s1=Employee("muna","Male",20,2000) # object create  got where constrcutor 
s1.show()
s2=Employee("rita","female",25,5000) # object create  got where constrcutor 
s2.show()
