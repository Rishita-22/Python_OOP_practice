class Demo:
    count = 0  # class variable

    def __init__(self):
        Demo.count += 1

obj1 = Demo()
obj2 = Demo()
print("Count =", Demo.count)  # 2

""" o/p -
Count = 2 
"""