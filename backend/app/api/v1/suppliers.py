from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.schemas.supplier import (
    SupplierCreate,
    SupplierResponse,
)
from app.services.supplier_service import SupplierService

router = APIRouter(
    prefix="/suppliers",
    tags=["Suppliers"],
)


@router.post(
    "/{business_id}",
    response_model=SupplierResponse,
)
def create_supplier(
    business_id: str,
    request: SupplierCreate,
    db: Session = Depends(get_db),
):
    return SupplierService(db).create_supplier(
        business_id,
        request,
    )


@router.get(
    "/{business_id}",
    response_model=list[SupplierResponse],
)
def list_suppliers(
    business_id: str,
    db: Session = Depends(get_db),
):
    return SupplierService(db).list_suppliers(
        business_id
    )