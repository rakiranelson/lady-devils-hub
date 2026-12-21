from app.models.semester import Semester


def get_term_start_year(semester: Semester) -> int:
    """Given a Semester row, returns the academic year its exec term belongs to"""
    return semester.term_year if semester.semester == "fall" else semester.term_year - 1
