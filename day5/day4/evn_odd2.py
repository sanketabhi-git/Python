# 2) create a list of all odd or even numbers from 1 to 100 based on parameter(even or odd)

def even_odd_lst(str1):
    lst=[]
    if(str1.lower()=="even"):
        for i in range(1,101):
            if(i%2==0):
                lst.append(i)
    elif(str1.lower()=="odd"):
        for i in range(1,101):
            if(i%2!=0):
                lst.append(i)
    else:
        print("Not a valid input")
    return lst

