import sys
import os

# Add the backend root to the path so `app` can be imported
sys.path.append(os.path.dirname(__file__))

from app.database.session import Base, engine
from app.models import (
    User, Address, Restaurant, Category, MenuItem, Order, OrderItem
)
from scripts.seed import seed_data


def init_db():
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully!")
    
    print("\nSeeding database...")
    seed_data()
    print("Database seeded successfully!")


if __name__ == "__main__":
    init_db()
