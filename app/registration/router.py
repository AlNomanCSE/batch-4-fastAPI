from fastapi import APIRouter, status
from sqlalchemy import select
from app.core.deps import DbSession
from app.registration.models import Registration
from app.registration.schemas import (
    RegistrationCreate,
    RegistrationPatch,
    RegistrationRead,
)
from app.registration.service import registration_service

router = APIRouter(prefix="/registrations", tags=["Registration"])


@router.get("", response_model=list[RegistrationRead])
def list_registrations(db: DbSession):
    return db.scalars(select(Registration).order_by(Registration.id.desc())).all()


@router.post("", response_model=RegistrationRead, status_code=status.HTTP_201_CREATED)
def create_registration(payload: RegistrationCreate, db: DbSession):
    return registration_service.create(db, payload.model_dump())


@router.get("/{registration_id}", response_model=RegistrationRead)
def get_registration(registration_id: int, db: DbSession):
    return registration_service.get_or_404(db, registration_id)


@router.put("/{registration_id}", response_model=RegistrationRead)
def update_registration(
    registration_id: int, payload: RegistrationCreate, db: DbSession
):
    obj = registration_service.get_or_404(db, registration_id)
    return registration_service.update(db, obj, payload.model_dump())


@router.patch("/{registration_id}", response_model=RegistrationRead)
def partial_update_registration(
    registration_id: int, payload: RegistrationPatch, db: DbSession
):
    obj = registration_service.get_or_404(db, registration_id)
    return registration_service.update(db, obj, payload.model_dump(exclude_unset=True))


@router.delete("/{registration_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_registration(registration_id: int, db: DbSession):
    registration_service.delete(
        db, registration_service.get_or_404(db, registration_id)
    )
