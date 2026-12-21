from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.db.connection import Base


class PlayerPosition(Base):
    __tablename__ = "player_positions"

    position_id: Mapped[int] = mapped_column(
        ForeignKey("positions.id"), primary_key=True
    )
    user_id: Mapped[int] = mapped_column(
        ForeignKey("players.user_id"), primary_key=True
    )
