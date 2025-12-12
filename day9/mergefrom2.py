file1=open("new_file.txt","r")
file2=open("copyfile.txt","r")

file3=open("mergefile.txt","w")
file3.write(file1.read()+"\n"+file2.read()+"\n")
print("data from file 1 and file 2 is merged and saved in file 3")
file1.close()
file2.close()
file3.close()