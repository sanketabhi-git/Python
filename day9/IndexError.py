lst=[4,5,1,2,3,6,7,8,9,10]



try:
    inp = int(input("Enter the index of the item you want to find: "))
    print(lst[inp])
except IndexError:
    print("Index out of range")
except Exception as e:
    print("Something went wrong",e)
finally:
    print("Thank you") #this will be always executed