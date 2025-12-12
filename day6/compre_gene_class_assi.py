#create alist of numbers from 1 to 10
l=[i for i in range(1,11)]
print("No from 1 to 10")
print(l)

#create a list of even numbers from 1 to 100
l=[i for i in range(1,101) if i%2==0]
print(" Even No from 1 to 100")
print(l)

#create a list of all even num from 1 to 50 and al odd numbers from 51 to 100
def even_odd(n):
        if n<51 and n>0:
            if(n%2==0):
                return True
        elif(n>50 and n<101):
            if(n%2!=0):
                return True

l=[i for i in range(1,101) if even_odd(i)==True ]
print(" Even No from 1 to 50 & odd no from 51 to 100")
print(l)

#create a list of all factorial from 1 to 10
def factorial(n):
    if(n==1):
        return 1

    return n*factorial(n-1)

l=[factorial(i) for i in range(1,11)]
print("factorial of nos from 1 to 10")
print(l)


#create a list of all prime numbers from 2 to 100
def prime(n):
    for i in range(2,n):
        if n%i==0:
            return False
    else:
        return True
print("prime no from 2 to 100")
l=[i for i in range(2,101) if prime(i)==True ]
print(l)

print("Odd Numbers from 1 to 10 using genrator for loop method")
l=(i for i in range(1,11) if i%2!=0)
print(next(l))
print(next(l))
print(next(l))
print(next(l))
print(next(l))

print("Odd Numbers from 1 to 10 using genrator next method")
l=(i for i in range(1,11) if i%2!=0)
for i in l:
    print(i)

print("counter from low to high using yeild for loop")
def counter(low,high):
    for i in range(low,high):
        yield i

for n in counter(1,10):
    print(n)

print("counter from low to high using yeild next method")
def conter(low,high):
    for i in range(low,high):
        yield i

x=conter(1,10)
try:
    print(next(x))
    print(next(x))
    print(next(x))
    print(next(x))
    print(next(x))
    print(next(x))
    print(next(x))
    print(next(x))
    print(next(x))
    print(next(x))
except StopIteration:
    print("StopIteration")


l=[i for i in range(1,11)]
print(type(l))

m=(i for i in range(1,11))
print(type(m))

n={i for i in range(1,11)}
print(type(n))

o={i:i*i for i in range(1,11)}
print(type(o))

#create a list of all string with 2 or ore vowels using comprehension
s=["hello","hi","bye","where","feel","fill"]

def vowels_checker(s1):
    count=0
    for i in s1:
        if i in "aeiouAEIOU":
            count+=1
    if count>=2:
        return True
    else:
        return False

l=[j for j in s if vowels_checker(j)==True]
print(l)

#you have list of names using comprehension create a list of names starting with 'a' and store it in upppercase
lst=["amit","rohit","abhi","sanket","aman"]
print("original list: ",lst)


new_lst=[i.upper() for i in lst if i.startswith("a")]
print("new list: ",new_lst)

#create a dictionary with all keys from 1 to 10 and val has to be evn or odd ex:={1:'odd',2:'even'}
def even_odd_checker(n):
    if n%2==0:
        return 'even'
    else:
        return 'odd'

dic={i:even_odd_checker(i) for i in range(1,11)}

print(dic)

#create a dictionary using following two lists

names=["abc","mno","pqr","xyz"]
marks=[90,55,78,66]
d={}
for i in range(0,len(names)):
        d[names[i]]=marks[i]

print(d)

#create a dictionary using following two lists (use map,zip,comprehension)

names=["abc","mno","pqr","xyz"]
marks=[90,55,78,66]
d={names[i]:marks[i] for i in range(0,len(names))}
print(d)



names = ["abc", "mno", "pqr", "xyz"]
marks = [90, 55, 78, 66]
result = dict(zip(names, marks))
print(result)  # {'abc': 90, 'mno': 55, 'pqr': 78, 'xyz': 66}

names = ["abc", "mno", "pqr", "xyz"]
marks = [90, 55, 78, 66]
result = dict(map(lambda pair: (pair), zip(names, marks)))
print(result)  # {'abc': 90, 'mno': 55, 'pqr': 78, 'xyz': 66}


#Invert the keys and values of the dictionary
di={'a':1,'b':2,'c':3}
dicc={di[i]:i for i in di}
print(dicc)

#create a list of squares of prime numbers from 2 to 100
lst1=[i*i for i in range(2,101) if prime(i)==True] #prime call is to the above written function
print(lst1)

#from given string extract all nos and create a list of numbers

s="aa12bb4c3d56"
list1=[int(i) for i in s if i.isnumeric()==True]
print(list1)