class Test:
	def __init__(self):
		self.a=10  #public
		self.__b=20 #private
	def show(self):
		print("show function")
		print(self.__b)
		self.__disp()
	def __disp(self):
		print("private disp function")
t=Test()
print(t.a)
t.show()

""" o/p - 
10
show function 
20
private disp function 
"""