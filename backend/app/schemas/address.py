from pydantic import BaseModel
from datetime import datetime


class AddressBase(BaseModel):
    street: str
    city: str
    state: str
    pincode: str
    country: str = "India"
    is_default: bool = False


class AddressCreate(AddressBase):
    pass


class AddressResponse(AddressBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True
