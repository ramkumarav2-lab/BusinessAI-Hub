from app.database import SessionLocal
from app.services.company_service import CompanyService
from app.services.user_service import UserService

db = SessionLocal()

company_service = CompanyService(db)
user_service = UserService(db)

company = company_service.get_company_by_email(
    "admin@businessaihub.com"
)

if company is None:
    raise RuntimeError("Company not found. Create it first.")

user = user_service.create_user(
    company_id=company.id,
    full_name="Ramkumar",
    email="ram@businessaihub.com",
    password="Password123",
)

db.commit()

print(user.id)
print(user.email)

db.close()
