#List using[], we can update delete any things in this list we can use multiple data types
List = ["hello","gold",1,7.5]

print(List[1])
print(List.index("hello"))

List.append("welcome")
list2 = List
print(List)
List[2]= 52
print(list2)
list3 = List +list2
print(list3)

manage =[1,2,1, 3,4,6,7,2,3,1,4]

manage1 = sorted(manage)
print(manage1)
arange = []
visited =[]
for i in manage1:
    arange.append(manage1.count(i))
print(arange)

print(arange)

#dictinary
dict = {"name":"john","age":25,"city":{'john':{"newyork"},"jane":{"boston":"usa"}}}
print(dict['city']['jane'])

print(dict.get("age"))
dict["email"]="john@example.com"
print(dict) 
