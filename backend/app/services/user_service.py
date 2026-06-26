from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.models.user import User
from app.repositories.user_repository import UserRepository


class UserService:

    def __init__(self, db: Session):
        self.db = db
        self.user_repo = UserRepository(db)

    def create_user(
        self,
        company_id: str,
        full_name: str,
        email: str,
        password: str,
        role: str = "OWNER",
    ) -> User:

        existing = self.user_repo.get_by_email(email)

        if existing:
            raise ValueError("User email already exists.")

        user = User(
            company_id=company_id,
            full_name=full_name,
            email=email,
            password=hash_password(password),
            role=role,
            is_active=True,
        )

        self.db.add(user)

        self.db.flush()

        self.db.refresh(user)

        return user

    def get_user(self, user_id: str):

        return self.user_repo.get(user_id)

    def get_user_by_email(self, email: str):

        return self.user_repo.get_by_email(email)

    def get_company_users(self, company_id: str):

        return self.user_repo.get_by_company(company_id)

    def deactivate_user(self, user: User):

        user.is_active = False

        self.db.flush()

        self.db.refresh(user)

        return user