def binary_to_decimal(number):
    decimal = 0
    for digit in str(number):
        decimal = decimal *2 + int(digit)
    return decimal
    
print(binary_to_decimal(1101))
print(binary_to_decimal(11011011))