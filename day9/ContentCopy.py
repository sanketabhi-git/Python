f=open("file.txt","r") # file from which you are copying data
data=f.read()
file=open("copyfile.txt","w") #file to which data is pasted
file.write(data)
file.close()
print("Data from file.txt is copied to copyfile.txt")