import pymysql as p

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


    #this is to display object in any required format like string or other __str__ is intended to do same but format is only str
    def __repr__(self):
        return (f"\nEmp Name: {self.e_name}\nEmp Id:{self.e_id} \nEmp Salary: {self.basicSalary}\nGross Salary:{self.calculate_gross()}\nNet Salary:{self.calculate_net()}")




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


def selectemployee():
    cursor.execute("select * from employees")
    print("Employee details:\n", cursor.fetchall())


def insertemployee(id, name, basicSalary, medicalAllowance,gross, net,kms_travelled,foodallow,otherallow,managerallow,pf,pt,hra,travelAllowance,phoneAllowance,category):
    sql = ("INSERT INTO employees (id, name, basicSalary, medicalAllowance, gross_slary, net_slary,kms_travelled,foodAllowance,otherAllowance"
           ",managerAllowance,pf,pt,hra,travelAllowance,phoneAllowance,category) VALUES (%s, %s, %s, %s, %s, %s,%s,%s, %s, %s, %s, %s, %s,%s,%s,%s)")
    values = (id, name, basicSalary, medicalAllowance, gross, net,kms_travelled,foodallow,otherallow,managerallow,pf,pt,hra,travelAllowance,phoneAllowance,category)
    cursor.execute(sql, values)
    print("Data Inserted Successfully")


def updateemployeesalary(ids, names):
    sql = "UPDATE employees SET name = %s WHERE id = %s"
    values = (names, ids)
    cursor.execute(sql, values)

    print("Data Updated Successfully")


def deleteemployees(ids):
    sql="DELETE FROM employees WHERE id = %s"
    values = (ids)
    cursor.execute(sql, values)
    print("Data Deleted Successfully")


print("Connecting to database")
conn = p.connect(host='localhost',user='dai',password='root@1234',database='demo',autocommit=True)
cursor=conn.cursor()
cursor.execute("create table if not exists employees(id int,name varchar(20),basicSalary int,medicalAllowance int,gross_slary int,net_slary int,"
               "kms_travelled int,foodAllowance int,otherAllowance int,managerAllowance int,pf int,pt int,hra int,travelAllowance int,phoneAllowance int,"
               "category varchar(20))")
while True:

    print("=============MENU=============")
    print("1. Employee Details")
    print("2. Insert Employee Details")
    print("3. Update Employee Salary Details")
    print("4. Delete Employee Details")
    print("5. Exit")
    print("===============================")
    choice=int(input())
    if choice==1:
        selectemployee()
    if choice==2:
        ch=int(input("Enter the number of employees you want to enter: "))
        for i in range(ch):
            type = int(input("Enter the employee type:\n 1.Manager\n 2.marketing executive "))
            if type==1:
                id=int(input("Enter the employee id: "))
                name=input("Enter the employee name: ")
                basicSalary=int(input("Enter the employee basic salary: "))
                medicalAllowance=int(input("Enter the employee medical allowance: "))
                m=Manager (id,name,basicSalary,medicalAllowance)
                gross=m.calculate_gross()
                net=m.calculate_net()
                foodallow=m.foodAllowance
                otherallow=m.otherAllowance
                managerallow=m.managerAllowance
                pf=m.pf
                pt=m.pt
                hra=m.hra
                insertemployee(id,name,basicSalary,medicalAllowance,int(gross),int(net),0,foodallow,otherallow,managerallow,pf,pt,
                               hra,0,0,"manager")
            if type==2:
                id=int(input("Enter the employee id: "))
                name=input("Enter the employee name: ")
                basicSalary=int(input("Enter the employee basic salary: "))
                medicalAllowance=int(input("Enter the employee medical allowance: "))
                kms_travelled=int(input("Enter the employee kms_travelled: "))
                M=marketing_executive(id,name,basicSalary,medicalAllowance,kms_travelled)
                gross=M.calculate_gross()
                net=M.calculate_net()
                pf=M.pf
                pt=M.pt
                hra=M.hra
                phoneAllowance=M.phoneAllowance
                travelAllowance=M.travelAllowance
                insertemployee(id,name,basicSalary,medicalAllowance,int(gross),int(net),kms_travelled,0,0,0,pf,pt,
                               hra,travelAllowance,phoneAllowance,"marketing executive")

    if choice==3:
        ids=int(input("Enter the employee id to update name: "))
        names=input("Enter the employee names: ")
        updateemployeesalary(ids,names)
    if choice==4:
        ids=int(input("Enter the employee id to delete employees: "))
        deleteemployees(ids)
    if choice==5:
        exit(0)














