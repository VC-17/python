n = int(input('Enter a number : '))
ans = 1
zero = False
if(n==0):
    print(ans)
    zero = True
while(n>0):
    ans = ans*n
    n= n-1

if(not zero):
    print(ans)
