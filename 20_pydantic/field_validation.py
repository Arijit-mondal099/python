from pydantic import BaseModel, field_validator, model_validator

class SignUp(BaseModel):
    username: str
    password: str
    confirm_password: str
    
    @field_validator("username")
    def validate_username(cls, value):
        if len(value) < 4:
            raise ValueError("Username must be 4 characters long!")
        return value

    @model_validator(mode="after")
    def validate_password(self):
        if self.password != self.confirm_password:
            raise ValueError("Password is not matching!")
        return self

user = SignUp(username="arijit", password="1234", confirm_password="1234")
