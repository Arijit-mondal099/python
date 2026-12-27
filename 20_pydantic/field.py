from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from enum import Enum

class Gender(str, Enum):
    MALE = "male",
    FEMALE = "femal",
    OTHRES = "others"

class Employee(BaseModel):
    id: int = Field(
        title="employee id",
        description="unique employee id"
    )
    name: str = Field(
        ..., # all required
        min_length=4,
        max_length=16
    )
    email: EmailStr
    salary: float = Field(
        ...,
        gt=10000,
        le=100000
    )
    age: int = Field(
        ...,
        gt=18,
        le=50
    )
    gender: Gender
    is_marid: Optional[bool] = False

employee = Employee(
    id=1,
    name="arijit mondal",
    email="arijitm717@gmail.com",
    salary=12000,
    age=22,
    gender=Gender.MALE
)
print(employee)
