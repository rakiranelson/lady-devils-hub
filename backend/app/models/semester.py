from sqlalchemy import String
from sqlalchemy import select
from sqlalchemy.orm import Mapped, mapped_column, Session

from app.db.connection import Base


class Semester(Base):
    __tablename__ = "semesters"

    id: Mapped[int] = mapped_column(primary_key=True)
    semester: Mapped[str] = mapped_column(String(10))
    term_year: Mapped[int]


def get_semester_id(semester, year, db: Session):
    return db.scalar(
        select(Semester).where(
            Semester.semester == semester, Semester.term_year == year
        )
    )
