def mul_without_operator(a,b):
    #output = 20 witout using * opeartor
    mul = 0
    for i in range(b):
        mul = mul + a
    return mul

print(mul_without_operator(10,20))
