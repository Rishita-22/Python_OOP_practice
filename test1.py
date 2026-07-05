class Complex:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def __str__(self):
        return f"{self.real} + i{self.imag}"

    def __repr__(self):
        return f"Complex({self.real}, {self.imag})"


t = Complex(10, 20)

print(t)         
print(str(t))
print(repr(t))  