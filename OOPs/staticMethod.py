# Static methods are methods that belong to a class rather than an instance of the class. They can be 
# called on the class itself, without creating an instance of the class. Static methods are defined 
# using the @staticmethod decorator.


# static methods can not be modified by the instance of the class, they can only be accessed through 
# the class itself.


class Car :
    def __init__(self, brand , model) :
        self.brand = brand
        self.model = model
    def fullName(self):
        return f"{self.brand} {self.model}"
    def fuel_type(self):
        return "petrol or diesel"
    # Static method does not restricts the object/instance accessibility , object can still access that 
    # method but the difference from normal method is that we dont need to use "self"
    @staticmethod
    def general_info():
        return "Cars are a popular mode of transportation."
    

class ElectricCar(Car):
    def __init__(self,brand,model,batterySize):
        super().__init__(brand,model)
        self.batterySize = batterySize
    @staticmethod
    def fuel_type():
        return "electric"


my_ev = ElectricCar("Tata","Punch",15)
my_car = Car("Hyundai" , "Exter")
print(my_ev.general_info())
print(my_car.general_info())
print(Car.general_info())
print(ElectricCar.general_info())
# print(my_ev.fuel_type())
# print(my_car.fuel_type())
# print(my_ev.brand)
# print(my_ev.model)
# print(my_ev.batterySize)
# print(my_ev.fullName()) 