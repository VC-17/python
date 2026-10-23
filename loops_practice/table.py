# print table of a number upto 10 but skip fifth iteration
n = int(input("Enter a number : "))
for i in range (1,11):
    if(i==5):
        continue
    else :
        print(n , "*" , i , " = ",n*i )