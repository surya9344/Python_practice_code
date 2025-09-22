#vowels count in sentences

sentence = input("Enter the sentence to find count of vowels: ")
string = sentence.lower()
list1 = ["a","e","i","o","u"]
count = 0
for char in string:
    if char in list1:
        count += 1
if count > 0:
    print("vowels count is:",count)
else:
    print("vowels not fount in sentence")