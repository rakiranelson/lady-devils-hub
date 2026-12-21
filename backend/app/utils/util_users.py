from sqlalchemy.orm import Session
from sqlalchemy import select

from datetime import date, datetime

from models.user import User
from models.executive import Executive


def build_stints_from_semester_ids(semester_ids, still_active=False):
    """
    Collapses a sorted list of semester_ids into (start, end) stint pairs,
    splitting wherever there's a gap (a non-consecutive id)
    """
    stints = []
    start = prev = semester_ids[0]

    for sem_id in semester_ids[1:]:
        if sem_id != prev + 1:
            stints.append((start, prev))
            start = sem_id
        prev = sem_id

    stints.append((start, None if still_active else prev))
    return stints
