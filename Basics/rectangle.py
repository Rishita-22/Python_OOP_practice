class Rectangle:
    def __init__(self,l,b):   # constructor   but in java and c++ constructor same as classname
        self.length=l# instance variable  object data 
        self.breadth=b
        
    def show(self):
        print("Rectangle's Length=",self.length)
        print("Rectangle's Breadth=",self.breadth)
    def area(self):
        return self.length*self.breadth
    def perimter(self):
        print("Perimeter = ",2*(self.length+self.breadth))

R1=Rectangle(10,20)
R1.show()

print("area of rectangle=",R1.area())
R1.perimter()

