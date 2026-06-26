from sqlalchemy.orm import Session

from app.models.category import Category
from app.repositories.category_repository import CategoryRepository
from app.schemas.category import CategoryCreate


class CategoryService:

    def __init__(self, db: Session):
        self.db = db
        self.repo = CategoryRepository(db)

    def create_category(
        self,
        business_id: str,
        data: CategoryCreate,
    ) -> Category:

        existing = self.repo.get_by_name(
            business_id,
            data.name,
        )

        if existing:
            raise ValueError(
                "Category already exists."
            )

        category = Category(
            business_id=business_id,
            parent_id=data.parent_id,
            name=data.name,
            description=data.description,
            image_url=data.image_url,
            sort_order=data.sort_order,
        )

        self.db.add(category)
        self.db.commit()
        self.db.refresh(category)

        return category

    def list_categories(
        self,
        business_id: str,
    ):
        return self.repo.get_by_business(
            business_id
        )