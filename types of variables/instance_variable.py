class Demo:
    def __init__(self, val):
        self.x = val  # instance variable

obj1 = Demo(10)
obj2 = Demo(20)
print(obj1.x)  # 10
print(obj2.x)  # 20

""" o/p-
10
20
"""