def summ(*args): 
    # args is stored as a tuple
    for i in args :
        print(i,".")
    return sum(args)
print(summ(1,2))
print(summ(1,2,3,4))