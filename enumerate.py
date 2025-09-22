locations = ['home','school','market']
for index,i in enumerate(locations):
    print(index,i)
    
#enumerate() function always return index and value
#.items() function is use to print dictionary key and values

dict = {'a':1,'b':2,"c":3}
for index,(key,values) in enumerate(dict.items()):
    print(index,key,values)
      