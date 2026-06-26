from sqlalchemy.orm import Session

from app.models.company import Company
from app.repositories.company_repository import CompanyRepository


class CompanyService:

    def __init__(self, db: Session):
        self.db = db
        self.company_repo = CompanyRepository(db)

    def create_company(
        self,
        name: str,
        email: str,
        phone: str | None = None,
        industry: str | None = None,
    ) -> Company:

        existing = self.company_repo.get_by_email(email)

        if existing:
            raise ValueError("Company email already exists.")

        company = Company(
            name=name,
            email=email,
            phone=phone,
            industry=industry,
        )

        self.db.add(company)
        self.db.commit()
        self.db.refresh(company)

        return company

    def get_company(self, company_id: str):

        return self.company_repo.get(company_id)

    def get_company_by_email(self, email: str):

        return self.company_repo.get_by_email(email)

    def get_all_companies(self):

        return self.company_repo.get_all()

    def deactivate_company(self, company: Company):

        company.is_active = False

        self.db.commit()

        self.db.refresh(company)

        return company