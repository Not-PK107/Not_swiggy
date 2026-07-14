from pydantic import BaseModel
from datetime import datetime


class CategoryBase(BaseModel):
    name: str
    image_url: str | None = None


class CategoryCreate(CategoryBase):
    pass


class CategoryResponse(CategoryBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
