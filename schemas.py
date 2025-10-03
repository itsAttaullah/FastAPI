from pydantic import BaseModel
class UserBase(BaseModel):
    name: str
    email: str

class UserCreate(UserBase):
    pass    

class OrderBase(BaseModel):
    item_name: str
    price: float
    user_id: int

class OrderCreate(OrderBase):
    pass