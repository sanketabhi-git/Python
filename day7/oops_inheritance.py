# class Employee:
#     def __init__(self,emp_name,salary):
#         self.emp_name = emp_name
#         self.salary = salary
#
#     def info(self):
#         print(self.emp_name)
#         print(self.salary)
#
# class Developer(Employee):
#     def __init__(self,emp_name,salary):
#         super().__init__(emp_name,salary)
#
# e=Employee('Edinson',20000)
# e.info()
# d=Developer('Emilly',10000)
# d.info()



# class Car():
#     def __init__(self,make,model,year):
#         self.make = make
#         self.model= model
#         self.year = year
#
#     def info(self):
#         print("The ",self.make,self.model," is made in year",self.year)
#
# c1 = Car("Toyota","Hilux",2024)
# c1.info()