item = []
while True:
    things = input("Enter the things you purchase ( give 'done' after complete): ")
    if things.lower() == "done":
        break
    item.append(things)

print(f"Your purchased items are: {item}")

#loops
if 'dosa' in ['dosa','idli','vada']:
    print('yes it have dosa ')
    
    
mixed = [1,2,3,'hello',5.6]
for i in mixed:
    print(i)