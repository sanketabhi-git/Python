class Calculator():
    def __init__ (self, a=1, b=1):   # Giving default values for flexibility
        self.a = a
        self.b = b

    def div(self, a, b):
        return a / b

class Adv_Calculator(Calculator):
    def div(self, a, b):
        return a // b

c = Calculator(1, 2)
a = Adv_Calculator(1, 2)
print(c.div(1, 2))   # Output: 0.5
print(a.div(1, 2))   # Output: 0

