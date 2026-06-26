from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.schemas.brand import BrandCreate, BrandResponse
from app.services.brand_service import BrandService

router = APIRouter(
    prefix="/brands",
    tags=["Brands"],
)


@router.post("/{business_id}", response_model=BrandResponse)
def create_brand(
    business_id: str,
    request: BrandCreate,
    db: Session = Depends(get_db),
):
    return BrandService(db).create_brand(
        business_id,
        request,
    )


@router.get("/{business_id}", response_model=list[BrandResponse])
def list_brands(
    business_id: str,
    db: Session = Depends(get_db),
):
    return BrandService(db).list_brands(
        business_id
    )