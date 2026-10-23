# polymorphism is a fundamental concept in object-oriented programming (OOP) that allows objects of 
# different classes to be treated as objects of a common superclass. It enables a single interface to 
# represent different types of objects, allowing for flexibility and extensibility in code design.


# Here we are demonstrating polymorphism through method overriding. The base class Car has a method 
# fuel_type() that returns a string indicating the type of fuel used by the car. The derived class 
# ElectricCar overrides this and provides its own implementation of the fuel_type() method, returning 
# "electric" instead.
class Car :
    def __init__(self, brand , model) :
        self.brand = brand
        self.model = model
    def fullName(self):
        return f"{self.brand} {self.model}"
    def fuel_type(self):
        return "petrol or diesel"
    

class ElectricCar(Car):
    def __init__(self,brand,model,batterySize):
        super().__init__(brand,model)
        self.batterySize = batterySize
    def fuel_type(self):
        return "electric"


my_ev = ElectricCar("Tata","Punch",15)
my_car = Car("Hyundai" , "Exter")
print(my_ev.fuel_type())
print(my_car.fuel_type())
print(my_ev.brand)
print(my_ev.model)
print(my_ev.batterySize)
print(my_ev.fullName()) 
