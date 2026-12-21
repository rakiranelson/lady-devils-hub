from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.db.connection import Base


class PlayerSemester(Base):
    __tablename__ = "player_semesters"

    user_id: Mapped[int] = mapped_column(
        ForeignKey("players.user_id"), primary_key=True
    )
    semester_id: Mapped[int] = mapped_column(
        ForeignKey("semester.id"), primary_key=True
    )
