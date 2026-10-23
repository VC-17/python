string = input("Enter a string : ")
found = False
for char in string:
    n = string.count(char)
    if(n==1):
        print("First non repeating char is ",char)
        found = True
        break
if(not found):
    print("No non repeating char found")