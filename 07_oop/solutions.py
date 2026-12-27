class Car:
    # Class variable
    total_cars = 0
    
    # Constructure
    def __init__(self, brand, model):
        # Attributes
        self.__brand = brand # '__' in prefix mean private attribute
        self.model = model
        Car.total_cars += 1
    
    # Methods
    def display(self):
        return f"{self.__brand} {self.model}"
    
    @property
    def brand(self):
        return self.__brand
    
    def set_brand(self, new_brand):
        self.__brand = new_brand
        return self.__brand
    
    def type(self):
        return "Petrol"
    
    # Static method
    @staticmethod
    def dosc():
        return "Cars are mean of transports!"


# Single Inheritance
class Electric_Car(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size
        
    def type(self):
        return "Battery"


# Instance of the Car object
tata = Car("tata", "nano")

xiaomi = Electric_Car("xiaomi", "electric-car", 1000)
# print(xiaomi.type())

# print(Car.total_cars)
# print(Car.dosc())

# print(isinstance(xiaomi, Car))
# print(isinstance(xiaomi, Electric_Car))
