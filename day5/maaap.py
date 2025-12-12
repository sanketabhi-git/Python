
# squaring the lst
def myfunc(num):
    return num*num

l = [2,3,4,5,6,7,8,9,10]

x = list(map(myfunc, l))
print(x)
print(sorted(x))

print("----------------------------------------------------")

ages = [12,15,48,42,23,1,12,10]
def myfun(num):
    if num>18:
        return True
    else:
        return False

adult = list(filter(myfun, ages))
print(adult)
# print(sorted(adult))
# print(adult)
adult.reverse()
print(adult)