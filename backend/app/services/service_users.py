from fastapi import HTTPException, Request, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.user import User
from app.models.player import Player
from app.models.player_semester import PlayerSemester
from app.models.staff import Staff
from app.models.app_config import get_app_config
from app.models.semester import get_semester_id
from app.utils.util_users import build_stints_from_semester_ids


def get_previous_active_semester_ids(prev_active_semesters, db: Session):
    """
    Creates the user's previous active semesters IDs in order to backfill the player_semesters table
    ex:
    {
        ("fall", 2024),
        ("spring", 2025),
        ("fall", 2025),
        ("spring", 2026)
    }
    """

    semester_ids = []

    for term in prev_active_semesters:
        semester_id = get_semester_id(term[0], term[1], db)
        semester_ids.append(semester_id)

    semester_ids.sort()

    return semester_ids


def create_profile(request: Request, user_info, db: Session):
    """Adds user to the app DB given their profile information"""

    # get values from the session cookie
    netid = request.session.get("pending_netid")
    duke_email = request.session.get("pending_duke_email")
    user_type = request.session.get("pending_user_type")

    current_semester_id = get_app_config(db).current_semester_id

    if not netid or not duke_email or not user_type:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="No pending signup"
        )

    """
    - check format of phone number
    - check format of email
    - make sure first inital of first/last name are capital
    """

    new_user = User(
        firstname=user_info.firstname,
        lastname=user_info.lastname,
        user_type=user_type,
        phone_num=user_info.phone_num,
        netid=netid,
        duke_email=duke_email,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    semester_ids = get_previous_active_semester_ids(
        user_info.previous_active_semesters, db
    )

    # if user is a player
    if user_type == "player":
        new_player = Player(
            user_id=new_user.id,
            academic_level=user_info.academic_level,
            class_year=user_info.class_year,
            last_active_semester_id=current_semester_id,
            jersey_num=user_info.jersey_num,
        )

        db.add(new_player)
        db.commit()
        db.refresh(new_player)

        for sem_id in semester_ids:  # to handle backfilling
            new_row = PlayerSemester(user_id=new_player.user_id, semester_id=sem_id)
            db.add(new_row)

        new_row = PlayerSemester(
            user_id=new_player.user_id, semester_id=current_semester_id
        )
        db.add(new_row)
        db.commit()

    # if user is staff
    if user_type == "staff":

        semester_ids.append(current_semester_id)

        stints = build_stints_from_semester_ids(
            semester_ids=semester_ids, still_active=True
        )
        staff_entries = []
        for start, end in stints:
            new_staff = Staff(
                user_id=new_user.id,
                staff_role=user_info.staff_role,
                area_of_responsibility=user_info.area_of_responsibility,
                start_semester_id=start,
                end_semester_id=end,
            )
            staff_entries.append(new_staff)
        db.add_all(staff_entries)
        db.commit()

    request.session["user_id"] = new_user.id
    request.session.pop("pending_netid", None)
    request.session.pop("pending_duke_email", None)
    request.session.pop("pending_user_type", None)


def get_user_name(request: Request, db: Session):

    user_id = request.session.get("user_id")
    user = db.scalar(select(User).where(User.id == user_id))

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found."
        )

    return {
        "name": f"{user.firstname} {user.lastname}",
        "initials": f"{user.firstname[0]}{user.lastname[0]}",
    }
