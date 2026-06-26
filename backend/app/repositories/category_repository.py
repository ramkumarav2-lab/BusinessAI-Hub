from sqlalchemy.orm import Session

from app.models.category import Category
from app.repositories.base_repository import BaseRepository


class CategoryRepository(BaseRepository[Category]):

    def __init__(self, db: Session):
        super().__init__(Category, db)

    def get_by_name(
        self,
        business_id: str,
        name: str,
    ):

        return (
            self.db.query(Category)
            .filter(
                Category.business_id == business_id,
                Category.name == name,
            )
            .first()
        )

    def get_by_business(
        self,
        business_id: str,
    ):

        return (
            self.db.query(Category)
            .filter(Category.business_id == business_id)
            .order_by(Category.sort_order)
            .all()
        )