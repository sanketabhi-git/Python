l=[i for i in range(1,11)] #comprehension
print(l)

l=[i for i in range(1,11) if i%2==0] #comprehension for even number
print(l)

l={i for i in range(1,11) if i%2!=0} #comprehension for odd number
print(l)

# l=(i for i in range(1,11) if i%2!=0) <generator object <genexpr> at 0x000001F8B7563370>
# print(l)

def evenOdd(n):
    if n%2==0:
        return True
    else:
        return False


l=[i for i in range(1,11) if evenOdd(i)==True] #comprehension for even number using function
print(l)





l = [i for i in range(11)]
print(l)

l = [i for i in range(11) if i%2!=0]
print(l)


a = [10,20,0,2,"a","b"]
print(a)
a = ["10","20","a","b"]
def char(n):
    if n.isalpha():
        return True
    else:
        return False

l = [i for i in a if char(i)==True]
print(l)