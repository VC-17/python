class Car :
    # __init__ is a special method in Python classes. It is called a constructor and is automatically 
    # invoked when a new instance of the class is created. The purpose of the __init__ method is to 
    # initialize the attributes of the class with the values provided during object creation.
    # self is a reference to the current instance of the class. It allows you to access the attributes 
    # and methods of the class within its own methods. When you create an object of the class, 
    # self refers to that specific object, allowing you to set and retrieve its attributes.
    # self is similar to the "this" keyword in other programming languages, but it is explicitly defined 
    # as the first parameter of instance methods in Python.
    def __init__(self, userbrand , usermodel) :
        self.brand = userbrand
        self.model = usermodel

my_car = Car("Toyota", "Corolla")
print(my_car.brand)