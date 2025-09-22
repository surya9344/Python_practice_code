s = input("Enter the String: ")
rev = ""
s = s.lower()
for char in s:
    rev = char + rev
    
if s == rev:
    print("Entered String is palindrome")
else:
    print("Entered String is not palindrome")

