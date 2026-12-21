from sqlalchemy import String, ForeignKey, FetchedValue
from typing import Optional
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.connection import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    firstname: Mapped[str] = mapped_column(String(255))
    lastname: Mapped[str] = mapped_column(String(255))
    user_type: Mapped[str] = mapped_column(String(20))
    phone_num: Mapped[str] = mapped_column(String(20))

    netid: Mapped[str] = mapped_column(String(20))
    duke_email: Mapped[str] = mapped_column(String(255))

    is_admin: Mapped[bool] = mapped_column(FetchedValue())
