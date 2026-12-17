from fastapi import APIRouter, Depends, Request, status
from app.db.connection import get_db
from sqlalchemy.orm import Session

from app.db.connection import get_db
from app.services.service_auth import *

router = APIRouter(prefix="/auth", tags=["auth"])


@router.get("/login")
async def login_endpoint(request: Request, reg_code: str | None = None):
    return await login(request, reg_code)


@router.get("/callback")
async def callback_endpoint(request: Request, db: Session = Depends(get_db)):
    return await handle_callback(request, db)


@router.get("/me")
def me_endpoint(request: Request):
    return get_current_user(request)


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
def logout_endpoint(request: Request):
    logout(request)
    return
