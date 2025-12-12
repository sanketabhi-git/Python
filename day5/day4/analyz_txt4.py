#  4) write a function analyse_text(string) to perform following operations


# count no of words

# count no of words
# count the number of unique words
# count no. of vowels
# find the longest word
# find the shortest word
# find the most common shortest word

from os.path import split
def analyse_text(text):
    l = text.split()
    print("Number of words: ",len(l))


    # count the number of unique words
    s = set()
    for i in l:
        s.add(i.lower())
    print( "Number of unique words: ",len(s))


    # count no. of vowels
    l = ["a","e","i","o","u"]
    count = 0
    for i in text:
        if i.lower() in l:
            count += 1

    print("Number of vowels: ",count)


    # find the longest word
    # find the shortest word
    l = text.split()
    for i in l:
        longe = max(l, key=len)
        shorte = min(l, key=len)
    print("Longest word is : ", longe)
    print("Shortest word is : ",shorte)

    # find the most common shortest word
    d = {}
    for i in l:
        if len(i) in d:
            d[len(i)].append(i)
        else:
            d[len(i)] = [i]
    print(d)
    print(max(d.values(),key=len))