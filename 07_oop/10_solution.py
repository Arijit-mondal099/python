from solutions import Car

class Battery:
    def __init__(self, battery):
        self.__battery = battery
        
    @property
    def battery(self):
        return self.__battery
    
    @battery.setter
    def battery(self, val):
        self.__battery = val

class Engine:
    def __init__(self, engine):
        self.__engine = engine
    
    @property
    def engine(self):
        return self.__engine
    
    @engine.setter
    def setter(self, val):
        self.__engine = val

class Supercar(Car, Battery, Engine):
    def __init__(self, brand, model, battery, engine):
        Car.__init__(self, brand, model)
        Battery.__init__(self, battery)
        Engine.__init__(self, engine)

car = Supercar("Ferrari", "SF90", 100, "V8")

print(car.battery)
car.battery = 120
print(car.battery)
