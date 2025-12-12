import numpy as np
l=[10,20,30,40,50,60,70,80,1,4,555,901,9]
m=[20,40,60,80,100,120,140,160,2,8,1110,1802,18]
n=np.array(l,dtype="int16")
o=np.array(m,dtype="int16")
print(n)

for i in n:
    print(i)
n.sort()
print("Sorted Array l: ",n)
o.sort()
print("Sorted Array o: ",o)

#arithmetic operations on numpy array
print(n+o)
print(n-o)
print(n*o)
print(n/o)



# operations
arr1 = np.array([1,2,3,4])
arr2 = np.array([1,20, 15])

print(np.mean(arr1))
print(np.median(arr1))
print(np.std(arr1))          # standard deviation



x = np.concatenate((arr1,arr2))
print(x)


arr1 = np.array(["abc",'wwe',"xyz"])
arr2 = np.array(['def','roman','vw'])

print(arr1 + arr2)


x = np.concatenate((arr1, arr2))
print(x)



# random numbers
from numpy import random

x = random.randint(1,100,size=5)
print(x)


x = random.rand()
print(x)



x = np.array([[1,"abc",10000], [2,"sanket",200000], [3,"unknown", 321654], [4, "xyz", 47185]])

print(x)

for i in x:
    if int(i[2]) > 50000:
        print(f"{i[1]} salary is : {i[2]}")



