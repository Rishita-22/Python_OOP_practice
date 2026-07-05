class Test:
    def __init__(self,x,y):
        self.x=x
        self.y=y
t=Test(10,20)
t1=Test(30,40)
t2=Test(50,60)  #t2=Test()  error no argument
print(t.__dict__)
print(t1.__dict__)
print(t2.__dict__)




"""o/p:
{'x': 10, 'y': 20}
{'x': 30, 'y':40}
{'x': 50, 'y': 60}"""




