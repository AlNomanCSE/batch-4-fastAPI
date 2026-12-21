from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class RegistrationBase(BaseModel):
    first_name: str = Field(max_length=100, examples=["Abdullah Al"])
    last_name: str = Field(max_length=100, examples=["Noman"])
    email: EmailStr = Field(examples=["noman@gmail.com"])
    uname: str = Field(min_length=5, max_length=15, examples=["123noman"])


class RegistrationCreate(RegistrationBase):
    password: str = Field(min_length=5, max_length=20, examples=["secret12345"])


class RegistrationPatch(BaseModel):
    first_name: str | None = Field(max_length=100, default=None)
    last_name: str | None = Field(max_length=100, default=None)
    email: EmailStr | None = None
    uname: str | None = Field(min_length=5, max_length=15, default=None)
    password: str | None = Field(min_length=5, max_length=20, default=None)


class RegistrationRead(RegistrationBase):
    id: int
    created_at: datetime
    updated_at: datetime
