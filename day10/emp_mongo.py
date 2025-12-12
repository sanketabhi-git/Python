import pymongo

client = pymongo.MongoClient("mongodb://localhost:27017/")
print(client.list_database_names())

db = client['emp']
e = db["emp1"]

class Employee:
    def __init__(self, id, name, salary):
        self.id = id
        self.name = name
        self.salary = salary

    def insert(self):
        data = {"_id":self.id, "name":self.name, "salary":self.salary}
        e.insert_one(data)
        print("Insert sucessfull")

    def update(self,salary):
        e.update_one({"ename":self.name},{"$set": {"salary": salary}})

    def display(self):
        data = list(e.find())
        print(data)

e1 = Employee(id=1, name="sanket", salary=2007800)
e2 = Employee(id=2, name="abhi", salary=2000450)

# e1.insert()
# e2.insert()

Employee.display()

