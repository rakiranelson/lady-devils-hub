from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel
from fastapi import APIRouter, Depends, status, Request
from sqlalchemy.orm import Session
from typing import Optional, Literal

from app.db.connection import get_db

from app.services.service_users import *

router = APIRouter(prefix="/users", tags=["users"])


class UserCreate(BaseModel):
    firstname: str
    lastname: str
    phone_num: str

    # if player
    academic_level: Optional[str] = None
    class_year: Optional[int] = None
    jersey_num: Optional[int] = None

    # if staff
    staff_role: Optional[str] = None
    area_of_responsibility: Optional[str] = None


class NameResponse(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, validate_by_name=True)

    name: str
    initials: str


@router.post(
    "/create-profile", response_model=None, status_code=status.HTTP_201_CREATED
)
def create_profile_endpoint(
    request: Request, user_info: UserCreate, db: Session = Depends(get_db)
):
    return create_profile(request, user_info, db)


@router.get("/get-name", response_model=NameResponse, status_code=status.HTTP_200_OK)
def get_user_name_endpoint(request: Request, db: Session = Depends(get_db)):
    return get_user_name(request, db)
