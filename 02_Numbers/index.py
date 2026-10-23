x = 3
y = 2
z = x + y
print(z)
a = 100
b = 2.23
x = a + b
print(x)
print(int(x))

complex = 2 + 3j
print(complex)
print(complex*2)

import random
print(random.randint(1, 10)) 
# prints a random integer between 1 and 10
print(random.random())
# prints a random float between 0.0 and 1.0

l1 = [1, 2, 3, 4, 5]
print(random.choice(l1))
# it will print a random element from the list l1
random.shuffle(l1) # it will shuffle the list l1 in place
print(l1)

setone = {1, 2, 3, 4, 5}
seytwo = {4, 5, 6, 7, 8}
print(setone & seytwo) # prints the intersection of setone and seytwo
print(setone | seytwo) # prints the union of setone and seytwo
print(setone - seytwo) # prints the difference of setone and seytwo