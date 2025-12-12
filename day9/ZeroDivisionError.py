a=int(input("Enter a number: "))
b=int(input("Enter a number: "))

try:
    c=a/b
except ZeroDivisionError:
    print("Divide by zero error setting denominator 1")
    b=1
    c=a/b
except:
    print("Something went wrong") #precautionary measure

print(f"The result is: {c:.2f}")
