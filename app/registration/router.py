from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.deps import DbSession
from app.registration.models import Registration
from app.registration.schemas import (
    RegistrationCreate,
    RegistrationPatch,
    RegistrationRead,
)

router = APIRouter(prefix="/registrations", tags=["Registration"])


def check_unique(db: Session, data: dict, exclude_id: int | None = None) -> None:
    errors = {}
    for field, message in [
        ("email", "This email is already registred!"),
        ("uname", "This username is already taken!"),
    ]:
        if field not in data:
            continue
        stmt = select(Registration).where(getattr(Registration, field) == data[field])
        if exclude_id is not None:
            stmt = stmt.where(Registration.id != exclude_id)
        if db.scalars(stmt).first() is not None:
            errors[field] = [message]
    if errors:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=errors)


def get_or_404(db: Session, registration_id: int):
    obj = db.get(Registration, registration_id)
    if obj is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Not gettin the user"
        )
    return obj


@router.get("", response_model=list[RegistrationRead])
def list_regisrations(db: DbSession):
    stmt = select(Registration).order_by(Registration.id.desc())
    return db.scalars(stmt).all()


@router.post("", response_model=RegistrationRead, status_code=status.HTTP_201_CREATED)
def create_registration(payload: RegistrationCreate, db: DbSession):
    data = payload.model_dump()
    check_unique(db, data)
    obj = Registration(**data)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/{registration_id}", response_model=RegistrationRead)
def get_regisrations(registration_id: int, db: DbSession):
    return get_or_404(db, registration_id)


@router.put("/{registration_id}", response_model=RegistrationRead)
def update_registraion(
    registration_id: int, payload: RegistrationCreate, db: DbSession
):
    obj = get_or_404(db, registration_id)
    data = payload.model_dump()
    check_unique(db, data, exclude_id=obj.id)
    for field, value in data.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj


@router.patch("/{registration_id}", response_model=RegistrationRead)
def partial_update_registraion(
    registration_id: int, payload: RegistrationPatch, db: DbSession
):
    obj = get_or_404(db, registration_id)
    data = payload.model_dump(exclude_unset=True)
    check_unique(db, data, exclude_id=obj.id)
    for field, value in data.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj
