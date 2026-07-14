from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.schemas.restaurant import RestaurantResponse
from app.services.restaurant_service import RestaurantService

router = APIRouter(prefix="/restaurants", tags=["Restaurants"])


@router.get("", response_model=list[RestaurantResponse])
def get_restaurants(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=200),
    cuisine: str | None = None,
    search: str | None = None,
    db: Session = Depends(get_db),
):
    restaurant_service = RestaurantService(db)
    return restaurant_service.get_restaurants(
        skip=skip, limit=limit, cuisine=cuisine, search=search
    )


@router.get("/search", response_model=list[RestaurantResponse])
def search_restaurants(
    q: str,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=200),
    db: Session = Depends(get_db),
):
    restaurant_service = RestaurantService(db)
    return restaurant_service.get_restaurants(skip=skip, limit=limit, search=q)


@router.get("/{restaurant_id}", response_model=RestaurantResponse)
def get_restaurant(restaurant_id: int, db: Session = Depends(get_db)):
    restaurant_service = RestaurantService(db)
    return restaurant_service.get_restaurant(restaurant_id)
