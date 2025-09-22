#file handling r,w,a,a+,w+,r+,ab,wb,rb

with open("file.txt", "w") as file:
    file.write("hello guys")
    print(file.readline())
    