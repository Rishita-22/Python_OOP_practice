class Square:
    def __init__(self,s):   # constructor   but in java and c++ constructor same as classname
        self.side=s# instance variable  object data 
        
    def show(self):
        print("Square's side=",self.side)
        
    def area(self):
        return 2*self.side

    def perimter(self):
        print("Perimeter = ",4*self.side)

print("Enter Square's side: ")
x=int(input())

s1=Square(x)
s1.show()

print("area of square=",s1.area())
s1.perimter()

