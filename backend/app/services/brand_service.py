from sqlalchemy.orm import Session

from app.models.brand import Brand
from app.repositories.brand_repository import BrandRepository
from app.schemas.brand import BrandCreate


class BrandService:

    def __init__(self, db: Session):
        self.db = db
        self.repo = BrandRepository(db)

    def create_brand(
        self,
        business_id: str,
        data: BrandCreate,
    ) -> Brand:

        existing = self.repo.get_by_name(
            business_id,
            data.name,
        )

        if existing:
            raise ValueError(
                "Brand already exists."
            )

        brand = Brand(
            business_id=business_id,
            name=data.name,
            description=data.description,
            website=data.website,
            logo_url=data.logo_url,
            country=data.country,
        )

        self.db.add(brand)
        self.db.commit()
        self.db.refresh(brand)

        return brand

    def list_brands(
        self,
        business_id: str,
    ):
        return self.repo.get_all(
            business_id
        )