a=int(input("Enter a number: "))
b=int(input("Enter a number: "))
if(b!=0):
    c=a/b
    print(f"The result is: {c:.2f}")
else:
    print("Cant divide by zero setting b=1")
    b=1
    c=a/b
    print(f"The result is: {c:.2f}")