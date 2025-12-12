import pymongo


client = pymongo.MongoClient("mongodb://localhost:27017/")
print(client.list_database_names())

db = client["cdac"]
emp = db["employee"]

# data ={"_id":2 , "empid":20, "name": "qwert", "salary": 454545}

data1 ={"_id":3 , "empid":30, "name": "asdf", "salary": 181818}
data2 = {"_id":34, "empid":40, "name": "bnm", "salary": 77777}


emp.insert_many([data1,data2])
print(list(emp.find()))