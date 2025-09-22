def longestWord(string):
    l = 0
    w = ""
    words = string.split()
    for word in words:
        if len(word) > l:
            l = len(word)
            w = word
    return (w,l)

string = input("Enter sentence: ")
w,l = longestWord(string)
print(f"Logest word in the sentence: {w}")
print(f"length of the word is : {l}")