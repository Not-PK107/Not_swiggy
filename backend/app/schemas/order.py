from pydantic import BaseModel
from datetime import datetime
from app.models.order import OrderStatus


class OrderItemBase(BaseModel):
    menu_item_id: int
    quantity: int


class OrderItemCreate(OrderItemBase):
    pass


class OrderItemResponse(OrderItemBase):
    id: int
    order_id: int
    price: int
    created_at: datetime

    class Config:
        from_attributes = True


class OrderBase(BaseModel):
    restaurant_id: int
    delivery_address: str


class OrderCreate(OrderBase):
    order_items: list[OrderItemCreate]


class OrderResponse(OrderBase):
    id: int
    user_id: int
    total_amount: int
    status: OrderStatus
    created_at: datetime
    updated_at: datetime | None
    order_items: list[OrderItemResponse]

    class Config:
        from_attributes = True
