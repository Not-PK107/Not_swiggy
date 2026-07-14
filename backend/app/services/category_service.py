from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.category import Category
from app.repositories.category_repository import CategoryRepository
from app.schemas.category import CategoryCreate


class CategoryService:
    def __init__(self, db: Session):
        self.db = db
        self.category_repo = CategoryRepository(db)

    def get_category(self, category_id: int) -> Category:
        category = self.category_repo.get_category_by_id(category_id)
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Category not found"
            )
        return category

    def get_categories(self, skip: int = 0, limit: int = 100) -> list[Category]:
        return self.category_repo.get_categories(skip=skip, limit=limit)

    def create_category(self, category_create: CategoryCreate) -> Category:
        return self.category_repo.create_category(category_create)
