from pydantic import BaseModel
from datetime import datetime


class RestaurantBase(BaseModel):
    name: str
    description: str | None = None
    cuisine: str
    image_url: str | None = None
    rating: float = 4.0
    delivery_time: str
    price_for_two: int
    location: str | None = None


class RestaurantCreate(RestaurantBase):
    pass


class RestaurantResponse(RestaurantBase):
    id: int
    is_active: int
    created_at: datetime

    class Config:
        from_attributes = True
