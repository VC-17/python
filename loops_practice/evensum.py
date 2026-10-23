n = int(input("enter a number : "))
sum = 0
for num in range (0,n+1) : 
    if(num%2==0):
        sum+=num
print(sum)