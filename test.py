mobile = "1234567890"
masked= mobile[:-2]
print(masked)


# captalize() title() lower() upper()

Cap = "hEllo menu"
up = "iam surya"
low = "KELLO"
tit = "mORning with YOU"

print(Cap.capitalize())
print(up.upper())
print(low.lower())
print(tit.title())

#split is use to split the words and any other by using
feedback = "Great job on the string manipulations!"
print( f"Position of manipulation: {feedback.find("manipulation")}")

print(f"feedback length in words: {len(feedback.split())}")
word = "mano haran"
print(f"{[word[0] for word in word.split()]}")
# strip is using to delete the spaces between front and back of the word or sentences, but it can't delete inside the sentence spaces 

man = "    anuj     "
print(man.strip())

sentence  = "     Good Morning !"
print(sentence.strip())

T = "hello bro, what's happenning"
u = T.split(",")
print(u)