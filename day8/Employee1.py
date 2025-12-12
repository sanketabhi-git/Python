


class Employeee:
    count=0
    def __init__(self, id, name, salary):
        self.id = id
        self.name = name
        self.salary = salary
        Employeee.count += 1

    @staticmethod
    def getCount():
        return Employeee.count

    def displays(self):
        print("Employee ID : ", self.id)
        print("Employee Name : ", self.name)
        print("Employee Salary : ", self.salary)


e=Employeee(123,"Abhi",20000)

e1=Employeee(124,"Amit",21000)
e2=Employeee(125,"Abhay",22000)

print("Total Employee Count: ",Employeee.getCount())

e.displays()
