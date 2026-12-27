class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        
    def __str__(self):
        return f"{self.year} {self.make} {self.model}"
    
    def __repr__(self):
        return f"Car(make={self.make}, model={self.model}, year={self.year})"

# __str__()  — human-readable representation
# __repr__() — developer-oriented representation

# Where class is not contain __str__ then python search for __repr__, If repr is founded then call __repr__ method for fallback
# If there are not __str__ and __repr__ then it's show <__main__.car object at 0x000001...>
    
car1 = Car("tata", "nexon", 2022)
print(car1)
print(repr(car1))
print(car1.__repr__())
