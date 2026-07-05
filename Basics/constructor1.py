class MyClass:
    pass

print(MyClass.__init__)           # Show the constructor function
print(MyClass.__init__ == object.__init__)  # Check if it's inherited from object

""" <slot wrapper '__init__' of 'object' objects>
True"""