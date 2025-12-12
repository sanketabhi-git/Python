try:
    file=open("copyfile.txt","r")
    f=open("file.txt","a")
    data=file.read()
except FileNotFoundError:
    print("File not found")

l=data.split(" ")
c=len(l)
str1 ="No of words in \"copyfile.txt\""+str(c)
f.write(str1)
print("No of words saved to file .txt")
file.close()
f.close()
