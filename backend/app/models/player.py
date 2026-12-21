from sqlalchemy import ForeignKey
from typing import Optional
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.connection import Base
from app.models.player_position import PlayerPosition


class Player(Base):
    __tablename__ = "players"

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), primary_key=True)
    academic_level: Mapped[int]
    class_year: Mapped[int]
    last_active_semester_id: Mapped[Optional[int]]
    jersey_num: Mapped[Optional[int]]

    positions = relationship(
        "Position", secondary=PlayerPosition.__table__, back_populates="players"
    )

    user = relationship("User")

    # SELECT * FROM positions JOIN player_positions ... WHERE player_positions.user_id = this_player.user_id
