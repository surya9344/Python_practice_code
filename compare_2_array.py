# compare 2 array
arr1 = [1,3,4,7,8,5]
arr2 = [1,3,5,9,0]
com =[]
u1 = []
u2 = []
for i in arr1:
    if i in arr2:
        com.append(i)
    else:
        u1.append(i)

for i in arr2:
    if i not in arr1:
        u2.append(i)
        
print(com)
print(u1)
print(u2)
