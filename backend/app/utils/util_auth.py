from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select

from datetime import date, datetime
from app.core.timezone import LOCAL_TZ

from models.user import User
from models.executive import Executive


def extract_token(token, db: Session):
    """Extracts information token to get user information to set in the session cookie"""
    claims = token.get("userinfo", {})
    netid = claims.get("sub")

    user = db.scalar(select(User).where(User.netid == netid))
    user_id = user.id if user else None

    return netid, user_id


def get_current_term_start_year(today: date) -> int:
    """
    Fall semesters (aug–dec) belong to its own calendar year
    spring semesters (jan–jul) belong to the prior fall's year
    """
    return today.year if today.month >= 8 else today.year - 1


def get_is_exec(user_id, current_start_year, db: Session):
    is_exec = (
        db.scalars(
            select(Executive).where(
                Executive.user_id == user_id,
                Executive.term_start_year == current_start_year,
            )
        ).all()
        is not None
    )
    return is_exec
