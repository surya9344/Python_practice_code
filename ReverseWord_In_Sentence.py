#Reverse word in sentence

def wordReverse(string):
    rev = ""
    words = string.split()
    for word in words:
        rev = word + " " + rev
    return rev.strip()

string = input("Enter sentence: ")
reverse = wordReverse(string)

print(f"Reverse sentence is : {reverse}")