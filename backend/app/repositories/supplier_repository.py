from sqlalchemy.orm import Session

from app.models.supplier import Supplier
from app.repositories.base_repository import BaseRepository


class SupplierRepository(BaseRepository[Supplier]):

    def __init__(self, db: Session):
        super().__init__(Supplier, db)

    def get_by_company_name(
        self,
        business_id: str,
        company_name: str,
    ):
        return (
            self.db.query(Supplier)
            .filter(
                Supplier.business_id == business_id,
                Supplier.company_name == company_name,
            )
            .first()
        )

    def get_all(
        self,
        business_id: str,
    ):
        return (
            self.db.query(Supplier)
            .filter(
                Supplier.business_id == business_id
            )
            .order_by(Supplier.company_name)
            .all()
        )