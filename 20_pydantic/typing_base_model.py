from pydantic import BaseModel
from typing import List, Dict, Optional

class Cart(BaseModel):
    id: int
    user_id: int
    total: int
    products: List[str]
    quantities: Dict[str, int]
    
class Blog(BaseModel):
    id: int
    owner_id: int
    title: str
    content: str
    image_url: Optional[str] = None

cart_input_data = {
    "id": 1,
    "user_id": 1,
    "total": 200,
    "products": ["laptop", "muse", "keybord"],
    "quantities": {"laptop": 1, "muse": 2, "keybord": 3}
}

card_data = Cart(**cart_input_data)
print(cart_input_data)
