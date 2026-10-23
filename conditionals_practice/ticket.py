age = int(input("Enter your age : "))
day = input("what day you want to book ticket for : ")
price = 12 if age>=18 else 8
if(age<18):
    if(day=="wednesday"):
        print("you have to pay : " , price-2)
    else :
        print("you have to pay : ", price)

else : 
    if(day=="wednesday"):
        print("you have to pay : ", price-2)
    else :
        print("you have to pay : ",price)