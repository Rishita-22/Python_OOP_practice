x = 50  # global variable

def func():
    global x
    x = x + 1
    print("Global inside function:", x)

func()
print("Global outside function:", x)

""" o/p -
GLobal inside function: 51
Global outside function: 51
"""