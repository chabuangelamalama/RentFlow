from pydantic import BaseModel, ConfigDict, EmailStr, Field

class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

class Register(BaseModel):
    email: EmailStr
    password: str = Field(min_length=12, max_length=128)

class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    email: EmailStr
    role: str

class PropertyIn(Strict):
    name: str = Field(min_length=1, max_length=120)
    address: str = Field(min_length=1, max_length=255)

class PropertyOut(PropertyIn):
    model_config = ConfigDict(from_attributes=True, extra="ignore")
    id: int
