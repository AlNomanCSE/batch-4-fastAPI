from typing import Any, ClassVar

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import Base


class CRUDBase[ModelT: Base]:
    unique_fields: ClassVar[dict[str, str]] = {}

    def __init__(self, model: type[ModelT]) -> None:
        self.model = model

    def get(self, db: Session, obj_id: int) -> ModelT | None:
        return db.get(self.model, obj_id)

    def get_or_404(self, db: Session, obj_id: int) -> ModelT:
        obj = self.get(db, obj_id)
        if obj is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Not found."
            )
        return obj

    def validate_unique(
        self, db: Session, data: dict[str, Any], instance: ModelT | None = None
    ) -> None:
        errors: dict[str, list[str]] = {}
        for field, message in self.unique_fields.items():
            if field not in data:
                continue
            column = getattr(self.model, field)
            stmt = select(self.model).where(column == data[field])
            if instance is not None:
                stmt = stmt.where(self.model.id != instance.id)
            if db.scalars(stmt).first() is not None:
                errors[field] = [message]
        if errors:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=errors)

    def create(self, db: Session, data: dict[str, Any]) -> ModelT:
        self.validate_unique(db, data)
        obj = self.model(**data)
        db.add(obj)
        db.commit()
        db.refresh(obj)
        return obj

    def update(self, db: Session, obj: ModelT, data: dict[str, Any]) -> ModelT:
        self.validate_unique(db, data, instance=obj)
        for field, value in data.items():
            setattr(obj, field, value)
        db.commit()
        db.refresh(obj)
        return obj

    def delete(self, db: Session, obj: ModelT) -> None:
        db.delete(obj)
        db.commit()
