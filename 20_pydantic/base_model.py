from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str
    is_admin: bool = False # Default value

# See are are passing id as str but there is no pydantic error
# because pydantic isn't just validate the types 
# it also trying to convert the type if possible, if not possible the raise error
input_1 = { "id": "1", "name": "arijit", "is_admin": True }
user_1 = User(**input_1) # alaws unpack the dict

input_2 = { "id": 2, "name": "pritam" }
user_2 = User(**input_2)
