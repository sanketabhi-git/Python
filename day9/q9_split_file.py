f= open("new_file.txt","r")
data = f.read()

l = data.splitlines()
print(l)

def split1(n):
    j=0
    for i in range(0,len(l),n):
            with open(f"demo{j}.txt","w") as f1:
                for line in l[i:i+n]:
                    f1.write(line+"\n")
                j=j+1

split1(3)
