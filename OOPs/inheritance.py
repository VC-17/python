class Car :
    def __init__(self, brand , model) :
        self.brand = brand
        self.model = model
    def fullName(self):
        return f"{self.brand} {self.model}"

# inheritance is a fundamental concept in object-oriented programming (OOP) that allows a class 
# (called the child or subclass) to inherit attributes and methods from another class (called the parent 
# or superclass).
# super() is a built-in function in Python that is used to call methods from a parent class.
class ElectricCar(Car):
    def __init__(self,brand,model,batterySize):
        super().__init__(brand,model)
        self.batterySize = batterySize


my_ev = ElectricCar("Tata","Punch",15)

print(my_ev.brand)
print(my_ev.model)
print(my_ev.batterySize)
print(my_ev.fullName()) 

# my_car = Car("Toyota", "Corolla")
# print(my_car.brand)
# print(my_car.model)
# print(my_car.fullName())

# multiple inheritance is a feature in object-oriented programming (OOP) that allows a class to inherit
# attributes and methods from more than one parent class. In Python, a class can inherit from multiple 
# parent classes by specifying them in a comma-separated list within the parentheses of the class 
# definition. This allows the child class to access and utilize the attributes and methods of all its 
# parent classes, promoting code reuse and flexibility in design.