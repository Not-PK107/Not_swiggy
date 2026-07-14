import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database.session import SessionLocal, engine, Base
from app.models import Category, Restaurant, MenuItem


def seed_data():
    # Create tables
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    try:
        # Check if data already exists
        if db.query(Category).count() > 0:
            print("Data already exists!")
            return

        # Seed categories
        categories = [
            Category(name="Pizza", image_url="https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?w=400&h=300&fit=crop"),
            Category(name="Burgers", image_url="https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=400&h=300&fit=crop"),
            Category(name="Sushi", image_url="https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=400&h=300&fit=crop"),
            Category(name="Pasta", image_url="https://images.unsplash.com/photo-1473093295043-cdd812d0e601?w=400&h=300&fit=crop"),
            Category(name="Salads", image_url="https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=400&h=300&fit=crop"),
        ]
        db.add_all(categories)
        db.commit()
        for cat in categories:
            db.refresh(cat)

        # Seed restaurants
        restaurants = [
            Restaurant(
                name="Pizza Paradise",
                description="Best pizza in town with fresh ingredients!",
                cuisine="Italian",
                image_url="https://images.unsplash.com/photo-1513104890138-7c749659a591?w=800&h=400&fit=crop",
                rating=4.5,
                delivery_time="30-45 mins",
                price_for_two=800,
                location="Downtown",
                is_active=1
            ),
            Restaurant(
                name="Burger Barn",
                description="Juicy burgers with crispy fries!",
                cuisine="American",
                image_url="https://images.unsplash.com/photo-1481931098730-318b6f776db0?w=800&h=400&fit=crop",
                rating=4.3,
                delivery_time="25-35 mins",
                price_for_two=600,
                location="Westside",
                is_active=1
            ),
            Restaurant(
                name="Sushi Sensation",
                description="Authentic Japanese sushi and rolls!",
                cuisine="Japanese",
                image_url="https://images.unsplash.com/photo-1553621042-f6e147245754?w=800&h=400&fit=crop",
                rating=4.7,
                delivery_time="40-50 mins",
                price_for_two=1200,
                location="Eastside",
                is_active=1
            ),
        ]
        db.add_all(restaurants)
        db.commit()
        for rest in restaurants:
            db.refresh(rest)

        # Seed menu items for Pizza Paradise
        pizza_items = [
            MenuItem(
                restaurant_id=restaurants[0].id,
                category_id=categories[0].id,
                name="Margherita Pizza",
                description="Classic tomato, mozzarella, and basil",
                price=350,
                image_url="https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=400&h=300&fit=crop",
                is_veg=True,
                is_available=True
            ),
            MenuItem(
                restaurant_id=restaurants[0].id,
                category_id=categories[0].id,
                name="Pepperoni Pizza",
                description="Spicy pepperoni with extra cheese",
                price=450,
                image_url="https://images.unsplash.com/photo-1628840042765-356cda07504e?w=400&h=300&fit=crop",
                is_veg=False,
                is_available=True
            ),
            MenuItem(
                restaurant_id=restaurants[0].id,
                category_id=categories[0].id,
                name="Veggie Supreme",
                description="Loaded with fresh vegetables",
                price=400,
                image_url="https://images.unsplash.com/photo-1604382354936-07c5d9983bd3?w=400&h=300&fit=crop",
                is_veg=True,
                is_available=True
            ),
        ]
        db.add_all(pizza_items)

        # Seed menu items for Burger Barn
        burger_items = [
            MenuItem(
                restaurant_id=restaurants[1].id,
                category_id=categories[1].id,
                name="Classic Cheeseburger",
                description="Beef patty, cheese, lettuce, tomato, special sauce",
                price=250,
                image_url="https://images.unsplash.com/photo-1550547660-d9450f859349?w=400&h=300&fit=crop",
                is_veg=False,
                is_available=True
            ),
            MenuItem(
                restaurant_id=restaurants[1].id,
                category_id=categories[1].id,
                name="Veggie Burger",
                description="Plant-based patty with all the fixings",
                price=220,
                image_url="https://images.unsplash.com/photo-1550317138-10000687a72b?w=400&h=300&fit=crop",
                is_veg=True,
                is_available=True
            ),
            MenuItem(
                restaurant_id=restaurants[1].id,
                category_id=categories[1].id,
                name="Bacon Burger",
                description="Double patty with crispy bacon",
                price=350,
                image_url="https://images.unsplash.com/photo-1551782450-17144efb9c50?w=400&h=300&fit=crop",
                is_veg=False,
                is_available=True
            ),
        ]
        db.add_all(burger_items)

        # Seed menu items for Sushi Sensation
        sushi_items = [
            MenuItem(
                restaurant_id=restaurants[2].id,
                category_id=categories[2].id,
                name="California Roll",
                description="Crab, avocado, cucumber",
                price=500,
                image_url="https://images.unsplash.com/photo-1553621042-f6e147245754?w=400&h=300&fit=crop",
                is_veg=False,
                is_available=True
            ),
            MenuItem(
                restaurant_id=restaurants[2].id,
                category_id=categories[2].id,
                name="Salmon Nigiri",
                description="Fresh salmon on seasoned rice",
                price=600,
                image_url="https://images.unsplash.com/photo-1485921325833-c519f76c4927?w=400&h=300&fit=crop",
                is_veg=False,
                is_available=True
            ),
            MenuItem(
                restaurant_id=restaurants[2].id,
                category_id=categories[2].id,
                name="Cucumber Roll",
                description="Simple and fresh cucumber",
                price=350,
                image_url="https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=400&h=300&fit=crop",
                is_veg=True,
                is_available=True
            ),
        ]
        db.add_all(sushi_items)

        db.commit()

        print("Seeding complete!")

    except Exception as e:
        db.rollback()
        print(f"Error seeding data: {e}")
    finally:
        db.close()


if __name__ == "__main__":
    seed_data()
