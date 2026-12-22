from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel
from fastapi import APIRouter, Depends, Request, status
from app.db.connection import get_db
from sqlalchemy.orm import Session

from app.db.connection import get_db
from app.services.service_auth import *


class CurrentUserResponse(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, validate_by_name=True)

    id: int
    is_admin: bool
    is_exec: bool


router = APIRouter(prefix="/auth", tags=["auth"])


@router.get("/login")
async def login_endpoint(request: Request, reg_code: str | None = None):
    return await login(request, reg_code)


@router.get("/callback")
async def callback_endpoint(request: Request, db: Session = Depends(get_db)):
    return await handle_callback(request, db)


@router.get("/me", response_model=CurrentUserResponse)
def me_endpoint(request: Request, db: Session = Depends(get_db)):
    return get_current_user(request, db)


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
def logout_endpoint(request: Request):
    logout(request)
    return
