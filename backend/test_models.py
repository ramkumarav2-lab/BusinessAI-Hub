from app.models.company import Company
from app.models.user import User

print("Company Model:", Company.__tablename__)
print("User Model:", User.__tablename__)