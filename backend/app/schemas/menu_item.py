from pydantic import BaseModel
from datetime import datetime


class MenuItemBase(BaseModel):
    name: str
    description: str | None = None
    price: int
    image_url: str | None = None
    is_veg: bool = True
    is_available: bool = True


class MenuItemCreate(MenuItemBase):
    restaurant_id: int
    category_id: int


class MenuItemResponse(MenuItemBase):
    id: int
    restaurant_id: int
    category_id: int
    created_at: datetime

    class Config:
        from_attributes = True
