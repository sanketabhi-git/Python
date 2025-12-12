class A:
    def print(self):
        print("Ram Ram from A")

class B:
    def print(self):
        print("Ram Ram from B")

class Demo(A,B):
    pass


d=Demo()
d.print()#Ram Ram from A


class Demo(B,A):
    pass


d=Demo()
d.print()#Ram Ram from B
