lst=[4,5,1,2,3,6,7,8,9,10]

inp=int(input("Enter the index of the item you want to find: "))

if inp<len(lst) and inp>=-len(lst):
    print(f"The result is: {lst[inp]}")
else:
    print("Index out of range")