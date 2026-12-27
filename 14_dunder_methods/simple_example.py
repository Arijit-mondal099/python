class Counter:
    def __init__(self):
        self.count = 1
        
    def increase(self):
        self.count += 1
        
    def decrease(self):
        self.count -= 1
        
    # The __str__() method defines the human-readable string representation of an object
    def __str__(self):
        return str(self.count)
    
    # The __add__() method defines the behavior of the + operator for your objects
    def __add__(self, other):
        if isinstance(other, Counter):
            return self.count + other.count
        
        if isinstance(other, int):
            return self.count + other
        
        raise Exception("Invalid type")

# The __new__() method creates the object, and __init__() initializes it
counter1 = Counter.__new__(Counter)
Counter.__init__(counter1)
print(counter1)

counter2 = Counter()
# When print() receives an object, it requests its string representation
print(counter1)

# Both are same
print(counter1 + counter2)
print(counter1.__add__(counter2))

print(counter1 + "10")
