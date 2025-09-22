def removeChar(man,n):
    string =""
    for i in man:
        if n != i:
            string += i
    return string
manage = "hello world"
a = "o"
man = removeChar(manage,a)
print(man)
