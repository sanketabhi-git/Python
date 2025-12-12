# 5) from the list of strings filter out all the palindrome strings
def palind(lst):
    if lst == lst[::-1]:
        return True
    else:
        return False


# 6) In given list make every odd number square
def odd(num):
    l=[]
    if num%2!=0:
        return num*num
    else:
        return num


# 7) from the given list filter all string which have at least one character duplicate
def dup(str):
    if len(str) != len(set(str)):
        return True
    else:
        return False

# 8) Apply swapcase() to those string which are not titles in given list
# def swp(str):
#     if str[1].isupper():
#         return str.swapcase()
#     else:
#         return str

def swp(str):
    if str.istitle():
        return str
    else:
        return str.swapcase()

