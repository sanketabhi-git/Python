# q1)  #create a list of all numbers from 0 to n using function
from day4.lst_print1 import  list_creation as lc

print(lc(8))

print("-------------------------------------------------------------------")



# 2) create a list of all odd or even numbers from 1 to 100 based on parameter(even or odd)


from day4.evn_odd2 import even_odd_lst as eo
print(eo("even"))
print(eo("odd"))

print("-------------------------------------------------------------------")


# 3) create a function which takes two parameters min to max and return sum of the range

from day4.min_max3 import mini_maxi as mn
print(mn(10,20))


print("-------------------------------------------------------------------")


#  4) write a function analyse_text(string) to perform folllowing operations
# count no of words
# count the number of unique words
# count no. of vowels
# find the longest word
# find the shortest word
# find the most common shortest word

from day4.analyz_txt4 import analyse_text as at

at("write a A function function which will find key with maximum value in dictionary")


print("-------------------------------------------------------------------")




 # 5) from the list of strings filter out all the palindrome strings
from day4.map_filterr5 import palind as p

words = ["madam", "racecar", "level", "pyth"
                                      "on", "openai", "noon", "hello", "civic", "world"]
a = list(filter(p,words))
print(a)


print("-------------------------------------------------------------------")




# 6) In given list make every odd number square

from day4.map_filterr5 import odd
numbers = [12, 7, 9, 24, 35, 42, 51, 68, 77, 84]
print(numbers)
n = list(map(odd,numbers))
print(n)

print("-------------------------------------------------------------------")



# 7) from the given list filter all string which have at least one character duplicate

from day4.map_filterr5 import dup
test_strings = ["hello", "world", "banana", "python", "mississippi", "data", "unique", "level", "abc", "programming"]
z = list(filter(dup,test_strings))
print(z)

print("-------------------------------------------------------------------")




# 8) Apply swapcase() to those string which are not titles in given list
from day4.map_filterr5 import swp
lst = ["pYthON iS gReAT", "Advance Python","opENAi chAtGpt", "Anna","nAtUrAL laNgUaGe pRoCeSsInG", "Deep Learning"]

x = list(map(swp,lst))
print(x)
