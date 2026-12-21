from typing import Any, ClassVar

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import Base


class CRUDBase[ModelT: Base]:
    unique_fields: ClassVar[dict[str, str]] = {}

    def __init__(self, model: type[ModelT]) -> None:
        self.model = model

    # def create(self, db: Session, obj_id:int) -> ModelT:
    #     obj = self.model(**data)

    #     db.add(obj)
    #     db.commit()
    #     db.refresh(obj)

    #     return obj

    def get(self, db: Session, obj_id: int) -> ModelT | None:
        return db.get(self.model, obj_id)

    def get_or_404(self, db: Session, obj_id: int) -> ModelT:
       obj = self.get(db, obj_id)
    if obj is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Not Found.")
       return obj
        


