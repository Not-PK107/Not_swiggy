from sqlalchemy.orm import Session
from app.models.order import Order, OrderStatus
from app.models.order_item import OrderItem
from app.schemas.order import OrderCreate
from typing import List


class OrderRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_order(self, user_id: int, order_create: OrderCreate, total_amount: int) -> Order:
        db_order = Order(
            user_id=user_id,
            restaurant_id=order_create.restaurant_id,
            total_amount=total_amount,
            status=OrderStatus.PENDING,
            delivery_address=order_create.delivery_address,
        )
        self.db.add(db_order)
        self.db.flush()  # to get order.id

        for item in order_create.order_items:
            # Get menu item to get price
            menu_item = self.db.query(MenuItem).filter(MenuItem.id == item.menu_item_id).first()
            if not menu_item:
                raise ValueError(f"Menu item {item.menu_item_id} not found")

            db_order_item = OrderItem(
                order_id=db_order.id,
                menu_item_id=item.menu_item_id,
                quantity=item.quantity,
                price=menu_item.price * item.quantity,
            )
            self.db.add(db_order_item)

        self.db.commit()
        self.db.refresh(db_order)
        return db_order

    def get_orders_by_user_id(self, user_id: int) -> List[Order]:
        return (
            self.db.query(Order)
            .filter(Order.user_id == user_id)
            .order_by(Order.created_at.desc())
            .all()
        )

    def get_order_by_id_and_user_id(self, order_id: int, user_id: int) -> Order | None:
        return (
            self.db.query(Order)
            .filter(Order.id == order_id, Order.user_id == user_id)
            .first()
        )


# Import here to avoid circular import
from app.models.menu_item import MenuItem
