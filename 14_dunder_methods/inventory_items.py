class InventoryItem:
    """A class to demonstrate operator overloading for inventory management"""
    def __init__(self, name, quantity):
        self.name = name
        self.quantity = quantity
        
    def __str__(self):
        return f"{self.name} and {self.quantity}"
    
    def __repr__(self):
        return f"InventoryItem(name={self.name}, quantity={self.quantity})"
    
    # Arithmetic operator
    def __add__(self, other):
        if isinstance(other, InventoryItem) and self.name == other.name:
            return InventoryItem(self.name, self.quantity + other.quantity)
        raise ValueError("Cannot add items of diff types!")
    
    def __sub__(self, other):
        if isinstance(other, InventoryItem) and self.name == other.name:
            if self.quantity >= other.quantity:
                return InventoryItem(self.name, self.quantity - other.quantity)
            raise ValueError("Cannot sub more then available quantity!")
        raise ValueError("Cannot add items of diff types!")
    
    def __mul__(self, factor):
        if isinstance(factor, (int, float)):
            return InventoryItem(self.name, int(self.quantity * factor))
        raise ValueError("Mul factor must be an number!")
    
    def __truediv__(self, factor):
        if isinstance(factor, (int, float)) and factor != 0:
            return InventoryItem(self.name, self.quantity / factor)
        raise ValueError("Div factor must ben an non 0 number!")
    
    # Compraison operator
    def __eq__(self, other):
        if isinstance(other, InventoryItem):
            return self.name == other.name and self.quantity == other.quantity
        return False
    
    def __lt__(self, other):
        if isinstance(other, InventoryItem) and self.name == other.name:
            return self.quantity < other.quantity
        raise ValueError("Cannot compare diff types!")
    
    def __gt__(self, other):
        if isinstance(other, InventoryItem) and self.name == other.name:
            return self.quantity > other.quantity
        raise ValueError("Cannot compare diff types!")
    
def main():
    item1 = InventoryItem("apple", 50)
    item2 = InventoryItem("babana", 30)
    item3 = InventoryItem("apple", 30)
    
    print(item1 + item3)
    print(item1 - item3)
    print(item2 / 10)
    print(item2 * 2)
    
    print(item1 == item3)
    print(item1 > item3)
    print(item1 < item3)
    
    try:
        print(item1 * item2)
        print(item1 > 10)
    except ValueError as v:
        print(v)

if __name__ == "__main__":
    main()
