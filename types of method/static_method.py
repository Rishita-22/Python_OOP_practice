class Demo:
    @staticmethod
    def add(a, b):
        print("Sum =", a + b)

Demo.add(3, 4)   # better call by classname  
d1=Demo()
d1.add(5,7)   #valid  not recommand

""" o/p - 
Sum = 7 
Sum = 12 
"""