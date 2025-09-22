ar = [10,15,4,23,0]
n = len(ar)
for i in range(n-1):
    for j in range(n-1):
        if ar[j] > ar[j+1]:
            ar[j],ar[j+1] = ar[j+1],ar[j]
            
print(ar)