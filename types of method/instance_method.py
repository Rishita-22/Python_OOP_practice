class Demo:
    def __init__(self, x):
        self.x = x
    def show(self):  # instance method
        print("x =", self.x)

obj = Demo(10)  #object creation    obj ->object refernce
obj.show()
obj1 = Demo(20)  #object creation    obj ->object refernce
obj1.show()

""" o/p - 
x = 10
x = 20 
"""