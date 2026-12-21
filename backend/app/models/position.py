from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.connection import Base
from app.models.player_position import PlayerPosition


class Position(Base):
    __tablename__ = "positions"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20))
    abbreviation: Mapped[str] = mapped_column(String(5))

    players = relationship(
        "Player", secondary=PlayerPosition.__table__, back_populates="positions"
    )
