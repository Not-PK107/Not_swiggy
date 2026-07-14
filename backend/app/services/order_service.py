from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.repositories.order_repository import OrderRepository
from app.repositories.menu_item_repository import MenuItemRepository
from app.schemas.order import OrderCreate
from app.models.order import Order


class OrderService:
    def __init__(self, db: Session):
        self.db = db
        self.order_repo = OrderRepository(db)
        self.menu_item_repo = MenuItemRepository(db)

    def create_order(self, user_id: int, order_create: OrderCreate) -> Order:
        # Calculate total amount
        total_amount = 0
        for item in order_create.order_items:
            menu_item = self.menu_item_repo.get_menu_item_by_id(item.menu_item_id)
            if not menu_item:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Menu item {item.menu_item_id} not found",
                )
            total_amount += menu_item.price * item.quantity

        return self.order_repo.create_order(user_id, order_create, total_amount)

    def get_user_orders(self, user_id: int) -> list[Order]:
        return self.order_repo.get_orders_by_user_id(user_id)

    def get_order(self, order_id: int, user_id: int) -> Order:
        order = self.order_repo.get_order_by_id_and_user_id(order_id, user_id)
        if not order:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Order not found",
            )
        return order
