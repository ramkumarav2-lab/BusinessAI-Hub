from app.database import SessionLocal
from app.services.company_service import CompanyService

db = SessionLocal()

service = CompanyService(db)

company = service.create_company(
    name="BusinessAI Hub",
    email="admin@businessaihub.com",
    phone="9876543210",
    industry="Artificial Intelligence",
)

print(company.id)
print(company.name)
print(company.email)

db.close()