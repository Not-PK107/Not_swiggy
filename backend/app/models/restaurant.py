from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database.session import Base


class Restaurant(Base):
    __tablename__ = "restaurants"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    description = Column(Text, nullable=True)
    cuisine = Column(String, nullable=False)
    image_url = Column(String, nullable=True)
    rating = Column(Float, default=4.0)
    delivery_time = Column(String, nullable=False)  # e.g., "30-45 mins"
    price_for_two = Column(Integer, nullable=False)  # in cents or rupees
    location = Column(String, nullable=True)
    is_active = Column(Integer, default=1)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    menu_items = relationship("MenuItem", back_populates="restaurant")
    orders = relationship("Order", back_populates="restaurant")
