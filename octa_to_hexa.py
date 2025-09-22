def octal_to_hexadecimal(number):
    decimal = 0
    hex = ""
    for digit in str(number):
        decimal = decimal *8 + int(digit)
    while decimal > 0:
        remainder = decimal % 16
        if remainder < 10:
            hex = chr(48 + remainder) + hex
        else:
            hex = chr(87 + remainder) + hex
        decimal //= 16
    return hex

print("Output: ",octal_to_hexadecimal(17))
print(octal_to_hexadecimal((117)))
