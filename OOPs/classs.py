class Car :
    def __init__(self, userbrand , usermodel) :
        self.brand = userbrand
        self.model = usermodel
    def fullName(self):
        return f"{self.brand} {self.model}"

my_car = Car("Toyota", "Corolla")
print(my_car.brand)
print(my_car.model)
print(my_car.fullName())
# changing the brand attribute of the my_car instance
my_car.brand = "Honda"
print(my_car.brand) 