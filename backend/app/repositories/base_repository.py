from typing import Any, Generic, Optional, Type, TypeVar

from sqlalchemy.orm import Session

ModelType = TypeVar("ModelType")


class BaseRepository(Generic[ModelType]):

    def __init__(
        self,
        model: Type[ModelType],
        db: Session
    ):
        self.model = model
        self.db = db

    def create(self, obj: ModelType):

        self.db.add(obj)

        self.db.commit()

        self.db.refresh(obj)

        return obj

    def get(self, object_id: str):

        return self.db.get(self.model, object_id)

    def get_all(self):

        return self.db.query(self.model).all()

    def update(
        self,
        obj: ModelType,
        data: dict[str, Any]
    ):

        for key, value in data.items():
            setattr(obj, key, value)

        self.db.commit()

        self.db.refresh(obj)

        return obj

    def delete(self, obj: ModelType):

        self.db.delete(obj)

        self.db.commit()