class Demo:
    count = 0 #class variable
    @classmethod
    def update_count(cls):
        cls.count += 1
        print("Count =", cls.count)

Demo.update_count()

""" o/p -
Count = 1 
"""
"""