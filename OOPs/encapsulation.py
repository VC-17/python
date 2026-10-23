# Modify the car class to encapsulate the brand attribute , making it private and provide a getter
# method for it

# Encapsulation is a fundamental concept in object-oriented programming (OOP) that restricts direct 
# access to an object's attributes and methods. It allows you to control how the internal state of an 
# object is accessed and modified, promoting data integrity and security.
# to make an attribute private in Python, you can use a naming convention by prefixing the attribute name
# with a double underscore (__). This indicates that the attribute is intended for internal use within 
# the class and should not be accessed directly from outside the class. However, it's important to note 
# that this is just a convention and does not provide true access control like in some other programming 
# languages.To access the private attribute from outside the class, you can provide a public method 
# (getter) that returns the value of the private attribute. This allows controlled access to the 
# attribute




class Car :
    def __init__(self, userbrand , usermodel) :
        self.__brand = userbrand
        self.model = usermodel
    def get_brand(self):
        return self.__brand
    
    def fullName(self):
        return f"{self.__brand} {self.model}"

my_car = Car("Toyota", "Corolla")


print(my_car.get_brand())
# print(my_car.brand)  # This will raise an AttributeError because brand is now private
print(my_car.model)
print(my_car.fullName())

