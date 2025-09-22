import sys

if len(sys.argv) == 2:
    print("enter fullname and last name")
    sys.exit()
full_name =" ".join(sys.argv[1:])
print(full_name)

email = full_name.lower().replace(" ",".") + "@artless.com"

print("\n___Your profile___")
print("Name: ",full_name)
print("Email: " + email)
