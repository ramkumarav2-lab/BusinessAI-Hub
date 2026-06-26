from sqlalchemy.orm import Session

from app.models.supplier import Supplier
from app.repositories.supplier_repository import SupplierRepository
from app.schemas.supplier import SupplierCreate


class SupplierService:

    def __init__(self, db: Session):
        self.db = db
        self.repo = SupplierRepository(db)

    def create_supplier(
        self,
        business_id: str,
        data: SupplierCreate,
    ) -> Supplier:

        existing = self.repo.get_by_company_name(
            business_id,
            data.company_name,
        )

        if existing:
            raise ValueError(
                "Supplier already exists."
            )

        supplier = Supplier(
            business_id=business_id,
            **data.model_dump()
        )

        self.db.add(supplier)

        self.db.commit()

        self.db.refresh(supplier)

        return supplier

    def list_suppliers(
        self,
        business_id: str,
    ):
        return self.repo.get_all(
            business_id
        )