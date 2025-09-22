def eachCharOccur(string):
    chars={}
    for char in string:
        if char in chars:
            chars[char] += 1
        else:
            chars[char]= 1
    return chars

string = input("enter The string: ")
char = eachCharOccur(string)
for key,values in char.items():
    print(f"{key} : {values}")