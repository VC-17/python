# kwargs in python are a way to pass a variable number of keyword arguments to a function. 
# They are defined using the double asterisk (**) syntax in the function definition. 
# When you use **kwargs, it allows you to pass any number of keyword arguments to the function, 
# and they will be collected into a dictionary.

def print_kwargs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_kwargs(name="Alice", age=30, city="New York")
print_kwargs(country="USA", language="English")
print_kwargs(fruit="Apple", color="Red", taste="Sweet", price=1.5)