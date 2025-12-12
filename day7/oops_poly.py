class Calculator():
    def __init__(self,a,b):
        self.a=a
        self.b=b

    def add(self,a=0,b=0):
        return a+b

    def sub(self,a,b):
        return a-b

    def mult(self,a,b):
        return a*b

    def div(self,a,b):
        return a/b

c=Calculator(1,2)
print(c.add(1,2))
print(c.add(1))
print(c.add())
print(c.sub(1,2))
print(c.mult(1,2))
print(c.div(1,2))



# class Cal:
#     def add(self,a,b):
#         print(a+b)
#
#     def sub(self,a,b):
#         print(a-b)
#
# c1 = Cal()
# c1.add(10,20)
# c1.add(10.1,20.1)
# c1.add(10,20.5)