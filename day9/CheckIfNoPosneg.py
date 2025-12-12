from CustomPositiveError import CustomPositiveErrors
a=int(input("Enter a number: "))

try:
    if(a<0):
        raise CustomPositiveErrors("The numbers is negative")
    else:
        print("The number is positive",a)
except CustomPositiveErrors as e:
    print(f"Caught an error: {e}")