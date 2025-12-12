# 3) create a function which takes two parameters min to max and return sum of the range

def mini_maxi(m,n):
    sum =+0
    if m < n:
        for i in range(m,n+1):
            sum = sum + i
        return sum
