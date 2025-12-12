file=open("file.txt","r")
data=file.read()
l=[]
for line in data.splitlines():
        l.append(line)
print(l)
new_file=open("new_file.txt","w")
for i in l:
    if(i!=''):
        new_file.write(i+"\n")

file.close()
new_file.close()

