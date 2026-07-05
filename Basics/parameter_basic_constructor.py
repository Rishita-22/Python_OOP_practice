class Test:
    
    def __init__(self,x):
        print("parameter constructor")
    def __init__(self):
        print("basic constructor")
t=Test() # last constructor will be considered , o/p - basic constructor

""" class Test:  
    def __init__(self):
        print("basic constructor")
    def __init__(self,x):
        print("parameter constructor")

t=Test(10)
t1=Test() will show error as no parameter is given 
