class Student:
    def __init__(self,name,roll,mark):
        self.__name =name  # Private
        self.__rollno=roll
        self.__mark=mark
    def show(self):
    	print("my name=",self.__name)
    	print("my rollno=",self.__rollno)
    	print("my mark=",self.__mark)
    def update(self,name,rollno,mark):
    	self.__name=name
    	self.__rollno=rollno
    	self.__mark=mark
    @property
    def marks(self):            # getter
        return self.__marks
    @property
    def name(self):            # getter
        return self.__name
    @property
    def rollno(self):            # getter
        return self.__rollno

    @marks.setter
    def marks(self, value):     # setter
        if value >= 0:
            self.__marks = value
    @rollno.setter
    def rollno(self, value):     # setter
            self.__rollno =value
    @name.setter
    def name(self,name):     # setter
            self.__name = name
s=Student("muna",1,90.50)
s.show()
s.update("muna das",1,80.50)
s.show()
s.name="muna kumar das"
print(s.name)


""" o/p -
my name= muna
my roll no= 1
my mark= 90.5
my name= muna das
my roll no= 1
my mark= 80.5
muna kumar das
"""