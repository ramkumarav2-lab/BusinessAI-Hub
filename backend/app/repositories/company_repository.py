from sqlalchemy.orm import Session

from app.models.company import Company

from app.repositories.base_repository import BaseRepository


class CompanyRepository(
    BaseRepository[Company]
):

    def __init__(
        self,
        db: Session
    ):
        super().__init__(Company, db)

    def get_by_email(
        self,
        email: str
    ):

        return (
            self.db.query(Company)
            .filter(
                Company.email == email
            )
            .first()
        )