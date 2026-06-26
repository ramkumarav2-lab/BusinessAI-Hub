from app.database import SessionLocal
from app.repositories.company_repository import CompanyRepository

db = SessionLocal()

repo = CompanyRepository(db)

print(type(repo))