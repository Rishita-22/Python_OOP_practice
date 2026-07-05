class Demo:
    pass
d = Demo()
print(d.__init__)   #<method-wrapper'__init__' of Demo object at 0x000001C0000A6A50>

print(type(d.__init__)) # <class 'method-wrapper'>

