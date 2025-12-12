import pymysql as p

conn=p.connect(host="localhost",port=3306,user="dai",passwd="root@1234",db="daidb",autocommit=True)
cursor=conn.cursor()
cursor.execute("show databases")
database=cursor.fetchall()
print(database)
# cursor.execute("insert into employee values(103,'raj',85000)")
# cursor.execute("insert into employee values(104,'sham',80000)")
# cursor.execute("insert into employee values(105,'ram',90000)")
# print("Data inserted")


# cursor.execute("delete from employee where empid=103")
# cursor.execute("delete from employee where empid=104")
# cursor.execute("delete from employee where empid=105")
#
# print("Data deleted")

cursor.execute("update employee set empsalary=80000 where empid=102")
print("data updated")

cursor.execute("select * from employee")
data=cursor.fetchall()
print(data)
# cursor.execute("create table funtable (name varchar(20),age int)")

print("table created successfully")

cursor.execute("show tables")
table=cursor.fetchall()
print(table)
cursor.execute("select * from funtable")
data=cursor.fetchall()
print(data)


conn.close()