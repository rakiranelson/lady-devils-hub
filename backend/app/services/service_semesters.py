from sqlalchemy.orm import Session
from app.models.app_config import get_app_config
from app.models.semester import Semester


def get_current_semester(db: Session):
    config = get_app_config(db)
    semester_row: Semester = config.semester_row
    semester_term = semester_row.semester.capitalize()
    term_year = semester_row.term_year
    return {"semester": f"{semester_term} {term_year}"}
