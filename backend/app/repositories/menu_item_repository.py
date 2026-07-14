from sqlalchemy.orm import Session
from app.models.menu_item import MenuItem
from app.schemas.menu_item import MenuItemCreate


class MenuItemRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_menu_item_by_id(self, menu_item_id: int) -> MenuItem | None:
        return self.db.query(MenuItem).filter(MenuItem.id == menu_item_id).first()

    def get_menu_items_by_restaurant(
        self, restaurant_id: int, category_id: int | None = None, is_veg: bool | None = None
    ) -> list[MenuItem]:
        query = self.db.query(MenuItem).filter(MenuItem.restaurant_id == restaurant_id, MenuItem.is_available == True)
        if category_id:
            query = query.filter(MenuItem.category_id == category_id)
        if is_veg is not None:
            query = query.filter(MenuItem.is_veg == is_veg)
        return query.all()

    def create_menu_item(self, menu_item_create: MenuItemCreate) -> MenuItem:
        db_menu_item = MenuItem(**menu_item_create.model_dump())
        self.db.add(db_menu_item)
        self.db.commit()
        self.db.refresh(db_menu_item)
        return db_menu_item
