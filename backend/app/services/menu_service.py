from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.menu_item import MenuItem
from app.repositories.menu_item_repository import MenuItemRepository
from app.schemas.menu_item import MenuItemCreate


class MenuService:
    def __init__(self, db: Session):
        self.db = db
        self.menu_item_repo = MenuItemRepository(db)

    def get_menu_item(self, menu_item_id: int) -> MenuItem:
        menu_item = self.menu_item_repo.get_menu_item_by_id(menu_item_id)
        if not menu_item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Menu item not found"
            )
        return menu_item

    def get_menu_items_by_restaurant(
        self, restaurant_id: int, category_id: int | None = None, is_veg: bool | None = None
    ) -> list[MenuItem]:
        return self.menu_item_repo.get_menu_items_by_restaurant(
            restaurant_id=restaurant_id,
            category_id=category_id,
            is_veg=is_veg
        )

    def create_menu_item(self, menu_item_create: MenuItemCreate) -> MenuItem:
        return self.menu_item_repo.create_menu_item(menu_item_create)
