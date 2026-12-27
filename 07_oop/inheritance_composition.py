class Chai:
    def __init__(self, type):
        self.type = type
        
    def prepare(self):
        return f"Preparing {self.type} chai"
    
# Inheritance
class MasalaChai(Chai):
    def __init__(self):
        super().__init__("masala")
        
    def add_spices(self):
        return "Adding cardamom, ginger, cloves"
        
class ChaiShop:
    # Composition
    chai_cls = Chai
    
    def __init__(self):
        self.chai = self.chai_cls("regular")
        
    def serve(self):
        res = self.chai.prepare()
        return f"Serving {self.chai.type} chai in the shop, {res}."
    
# Composition with Inheritance    
class ChaiCafe(ChaiShop):
    masalachai_cls = MasalaChai
    
    def __init__(self):
        super().__init__()
        self.masalachai = self.masalachai_cls()

shop = ChaiShop()
print(shop.chai.prepare())
print(shop.serve())

cafe = ChaiCafe()
print(cafe.serve())
print(cafe.masalachai.add_spices())