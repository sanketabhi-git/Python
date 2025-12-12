try:
    file=open("copyfile.txt","r")
    data=file.read()
except FileNotFoundError:
    print("File not found")

str1="aeiouAEIOU"
count=0
for i in data:
    if i in str1:
        count=count+1
print("count of vowels in \"copyfile.txt\":",count)
