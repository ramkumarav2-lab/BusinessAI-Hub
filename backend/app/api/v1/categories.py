from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.schemas.category import (
    CategoryCreate,
    CategoryResponse,
)
from app.services.category_service import CategoryService

router = APIRouter(
    prefix="/categories",
    tags=["Categories"],
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post(
    "/{business_id}",
    response_model=CategoryResponse,
)
def create_category(
    business_id: str,
    request: CategoryCreate,
    db: Session = Depends(get_db),
):

    service = CategoryService(db)

    return service.create_category(
        business_id,
        request,
    )


@router.get(
    "/{business_id}",
    response_model=list[CategoryResponse],
)
def list_categories(
    business_id: str,
    db: Session = Depends(get_db),
):

    service = CategoryService(db)

    return service.list_categories(
        business_id
    )