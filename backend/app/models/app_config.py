from sqlalchemy import ForeignKey, String, select
from sqlalchemy.orm import Mapped, mapped_column, Session, relationship

from app.db.connection import Base


class AppConfig(Base):
    __tablename__ = "app_config"

    config_id: Mapped[int] = mapped_column(primary_key=True)
    current_semester_id: Mapped[int] = mapped_column(ForeignKey("semesters.id"))
    registration_code: Mapped[str] = mapped_column(String(20))

    semester_row = relationship("Semester")


def get_app_config(db: Session):
    return db.scalar(select(AppConfig))
