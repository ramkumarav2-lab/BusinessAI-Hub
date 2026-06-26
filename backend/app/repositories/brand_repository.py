from sqlalchemy.orm import Session

from app.models.brand import Brand
from app.repositories.base_repository import BaseRepository


class BrandRepository(BaseRepository[Brand]):

    def __init__(self, db: Session):
        super().__init__(Brand, db)

    def get_by_name(
        self,
        business_id: str,
        name: str,
    ):
        return (
            self.db.query(Brand)
            .filter(
                Brand.business_id == business_id,
                Brand.name == name,
            )
            .first()
        )

    def get_all(
        self,
        business_id: str,
    ):
        return (
            self.db.query(Brand)
            .filter(
                Brand.business_id == business_id
            )
            .all()
        )