from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.restaurant import Restaurant
from app.repositories.restaurant_repository import RestaurantRepository
from app.schemas.restaurant import RestaurantCreate


class RestaurantService:
    def __init__(self, db: Session):
        self.db = db
        self.restaurant_repo = RestaurantRepository(db)

    def get_restaurant(self, restaurant_id: int) -> Restaurant:
        restaurant = self.restaurant_repo.get_restaurant_by_id(restaurant_id)
        if not restaurant:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Restaurant not found"
            )
        return restaurant

    def get_restaurants(
        self, skip: int = 0, limit: int = 100, cuisine: str | None = None, search: str | None = None
    ) -> list[Restaurant]:
        return self.restaurant_repo.get_restaurants(
            skip=skip, limit=limit, cuisine=cuisine, search=search
        )

    def create_restaurant(self, restaurant_create: RestaurantCreate) -> Restaurant:
        return self.restaurant_repo.create_restaurant(restaurant_create)
