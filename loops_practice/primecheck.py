n = int(input("Enter a number : "))
found = False
for i in range (2,n):
    if(n%i==0):
        print("Not a prime number")
        found = True
        break
if(not found):
    print("Prime number")