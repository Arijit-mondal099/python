from pydantic import BaseModel, computed_field
from typing import List, Dict

class Cart(BaseModel):
    products: List[str]
    quantities: Dict[str, int]
    
    @computed_field
    @property
    def total_quantity(self) -> int:
        total = 0
        for q in self.quantities.values(): total += q
        return total

cart_input_data = {
    "products": ["laptop", "muse", "keybord"],
    "quantities": {"laptop": 1, "muse": 2, "keybord": 3}
}

cart_data = Cart(**cart_input_data)
print(cart_data)
