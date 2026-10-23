# decorators in Python are a way to modify or enhance the behavior of functions or methods without 
# changing their source code. They are often used to add functionality, such as logging, authentication, 
# or timing, to existing functions in a clean and reusable way.

# Timing function execution - write a decorator that measures the time taken by a function to execute


import time

def timer(func):
    def wrapper(*args,**kwargs):
        start = time.time()
        result = func(*args , **kwargs)
        end = time.time()
        print(f"{func.__name__} ran in {end-start} time")
        return result
    return wrapper

@timer
def example_function(n):
    time.sleep(n)

example_function(3)
# now this example_function is decorated with the timer decorator, which means that when we call 
# example_function(3), it will first execute the wrapper function defined inside the timer decorator. 
# The wrapper function will measure the time taken by example_function to execute and print it to the console.