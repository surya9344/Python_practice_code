#find duplicatein array
list1=[1,2,3,4,3,2,1,5,6,5,7,7,0,10,9,10,9]
dup= []
for i in list1:
    if list1.count(i) >1:
      dup.append(i)

duplicate = list(set(dup))
print(duplicate)  