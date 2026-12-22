from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.connection import get_db
from app.services.service_semesters import *


class CurrentSemesterResponse(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, validate_by_name=True)

    semester: str


router = APIRouter(prefix="/semesters", tags=["semesters"])


@router.get(
    "/current", response_model=CurrentSemesterResponse, status_code=status.HTTP_200_OK
)
def get_current_semester_endpoint(db: Session = Depends(get_db)):
    return get_current_semester(db)
