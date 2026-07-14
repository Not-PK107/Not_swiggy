from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.schemas.menu_item import MenuItemResponse
from app.services.menu_service import MenuService

router = APIRouter(prefix="/menu", tags=["Menu"])


@router.get("/{restaurant_id}", response_model=list[MenuItemResponse])
def get_menu_by_restaurant(
    restaurant_id: int,
    category_id: int | None = None,
    is_veg: bool | None = None,
    db: Session = Depends(get_db),
):
    menu_service = MenuService(db)
    return menu_service.get_menu_items_by_restaurant(
        restaurant_id=restaurant_id,
        category_id=category_id,
        is_veg=is_veg
    )
