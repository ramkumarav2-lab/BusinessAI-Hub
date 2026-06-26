"""Service: auth_service.py"""
from sqlalchemy.orm import Session

from app.core.security import (
    create_access_token,
    verify_password,
)
from app.services.company_service import CompanyService
from app.services.user_service import UserService


class AuthService:

    def __init__(self, db: Session):

        self.db = db

        self.company_service = CompanyService(db)
        self.user_service = UserService(db)

    def register(
        self,
        company_name: str,
        full_name: str,
        email: str,
        password: str,
        phone: str | None = None,
        industry: str | None = None,
    ):

        try:

            company = self.company_service.create_company(
                name=company_name,
                email=email,
                phone=phone,
                industry=industry,
            )

            user = self.user_service.create_user(
                company_id=company.id,
                full_name=full_name,
                email=email,
                password=password,
                role="OWNER",
            )

            self.db.commit()

            token = create_access_token(
                {
                    "sub": user.email,
                    "company_id": company.id,
                    "role": user.role,
                }
            )

            return {
                "company": company,
                "user": user,
                "access_token": token,
            }

        except Exception:

            self.db.rollback()

            raise

    def login(
        self,
        email: str,
        password: str,
    ):

        user = self.user_service.get_user_by_email(email)

        if user is None:
            raise ValueError("Invalid email or password.")

        if not verify_password(password, user.password):
            raise ValueError("Invalid email or password.")

        token = create_access_token(
            {
                "sub": user.email,
                "company_id": user.company_id,
                "role": user.role,
            }
        )

        return {
            "access_token": token,
            "user": user,
        }