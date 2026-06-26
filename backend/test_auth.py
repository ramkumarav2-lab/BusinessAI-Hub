from app.database import SessionLocal
from app.services.auth_service import AuthService

db = SessionLocal()

service = AuthService(db)

result = service.login(
    email="owner@shoppingmart.ai",
    password="Password123",
)

print(result["user"].full_name)
print(result["access_token"])

db.close()