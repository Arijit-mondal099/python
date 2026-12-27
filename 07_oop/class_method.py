class Chai:
    def __init__(self, type, size):
        self._type = type
        self._size = size
        
    def __str__(self):
        return f"type {self._type} chai and size {self._size}"
    
    # Getter
    @property
    def type(self):
        return self._type
    
    # Setter
    @type.setter
    def type(self, val):
        self._type = val
        return self._type
        
    # Class method class as first parameter
    @classmethod
    def chai_dict(cls, data):
        return cls(data["type"], data["size"])
    
    @classmethod
    def chai_str(cls, data):
        type, size = data.split(",")
        return cls(type, size)
    
    # Static don't need to pass self and cls (just like a normal func)
    @staticmethod
    def is_valid_size(size):
        return size.lower() in ["low", "large", "medium"]
    
chai1 = Chai("ginger", "medium")
chai2 = Chai.chai_dict({ "type": "lemon", "size": "large" })
chai3 = Chai.chai_str("black,low")

print(chai1)
print(chai2)
print(chai3)

print(chai1.type)
chai1.type = "tulshi"
print(chai1.type)

print(Chai.is_valid_size("low"))
