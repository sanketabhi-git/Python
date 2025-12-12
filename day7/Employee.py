class Employee:
    count=0
    def __init__(self,e_id,e_name,basicSalary,medicalAllowance):
        self.e_id=e_id
        self.e_name=e_name
        self.basicSalary=basicSalary
        self.pf=0.12*basicSalary
        self.pt=200
        self.hra=0.50*basicSalary
        self.medicalAllowance=medicalAllowance
        Employee.count+=1

    @staticmethod
    def getCount():
        return Employee.count


    def calculate_gross(self):
        return self.basicSalary+self.hra+self.medicalAllowance

    def calculate_net(self):
        return self.calculate_gross()-self.pf-self.pt

    # def details(self):
    #     print("=========Employee Details=========")
    #     print("Name:",self.e_name)
    #     print("ID:",self.e_id)
    #     print("Basic salary:",self.basicSalary)
    #     print("Medical allowance:",self.medicalAllowance)
    #     print("PF:",self.pf)
    #     print("PT:",self.pt)
    #     print("HRA:",self.hra)
    #     print("Gross salary:", self.calculate_gross())
    #     print("Net salary:", self.calculate_net())


    #this is to display object in any required format like string or other __str__ is intended to do same but format is only str
    def __repr__(self):
        return (f"\nEmp Name: {self.e_name}\nEmp Id:{self.e_id} \nEmp Salary: {self.basicSalary}\nGross Salary:{self.calculate_gross()}\nNet Salary:{self.calculate_net()}")

    #these methods are required  to compare objects based on specified field
    def __lt__(self, other):
        return self.basicSalary < other.basicSalary

    def __gt__(self, other):
        return self.basicSalary > other.basicSalary

    def __eq__(self, other):
        return self.basicSalary == other.basicSalary



class Manager(Employee):
    def __init__(self,e_id,e_name,basicSalary,medicalAllowance):

        super().__init__(e_id,e_name,basicSalary,medicalAllowance)
        self.foodAllowance=0.10*basicSalary
        self.otherAllowance=0.03*basicSalary
        self.managerAllowance=0.08*basicSalary

    def calculate_gross(self):
        return super().calculate_gross()+self.foodAllowance+self.otherAllowance+self.managerAllowance



class marketing_executive(Employee):
    def __init__(self,e_id,e_name,basicSalary,medicalAllowance,kms_travelled):
        super().__init__(e_id,e_name,basicSalary,medicalAllowance)
        self.phoneAllowance=1000
        self.travelAllowance=5*kms_travelled

    def calculate_gross(self):
        return super().calculate_gross() + self.phoneAllowance + self.travelAllowance





m=marketing_executive(101,"Abhi",500000,2500,85)
print(m)

M=Manager(102,"Amit",65000,3000)
print(M)


l=[m,M]

#for sort < > either __lt()__ or __gt()__ is required
l.sort()
print(l)
print(m==M)
print(m<M)
print(m>M)

print("Total Employees: ",m.get_count())



