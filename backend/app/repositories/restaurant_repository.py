from sqlalchemy.orm import Session
from app.models.restaurant import Restaurant
from app.schemas.restaurant import RestaurantCreate


class RestaurantRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_restaurant_by_id(self, restaurant_id: int) -> Restaurant | None:
        return self.db.query(Restaurant).filter(Restaurant.id == restaurant_id).first()

    def get_restaurants(
        self, skip: int = 0, limit: int = 100, cuisine: str | None = None, search: str | None = None
    ) -> list[Restaurant]:
        query = self.db.query(Restaurant).filter(Restaurant.is_active == 1)
        if cuisine:
            query = query.filter(Restaurant.cuisine.ilike(f"%{cuisine}%"))
        if search:
            query = query.filter(Restaurant.name.ilike(f"%{search}%"))
        return query.offset(skip).limit(limit).all()

    def create_restaurant(self, restaurant_create: RestaurantCreate) -> Restaurant:
        db_restaurant = Restaurant(**restaurant_create.model_dump())
        self.db.add(db_restaurant)
        self.db.commit()
        self.db.refresh(db_restaurant)
        return db_restaurant
