from authlib.integrations.starlette_client import OAuth
from fastapi import HTTPException, status
from fastapi.responses import RedirectResponse
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.config import settings
from app.models.app_config import get_app_config
from app.models.executive import Executive
from app.models.user import User
from app.utils.util_semesters import get_term_start_year

oauth = OAuth()
oauth.register(
    name="duke",
    client_id=settings.DUKE_CLIENT_ID,
    client_secret=settings.DUKE_CLIENT_SECRET,
    authorize_url=settings.DUKE_AUTHORIZATION_URL,
    access_token_url=settings.DUKE_TOKEN_URL,
    client_kwargs={"scope": "openid profile email"},
)

HOMEPAGE = settings.ALLOWED_ORIGINS[0]


async def login(request, reg_code):
    """Redirects the browser to Duke's login page, or skips if the user already logged in"""
    if request.session.get("user_id"):
        return RedirectResponse(url=HOMEPAGE)
    if reg_code:
        request.session["pending_signup_code"] = reg_code
    return await oauth.duke.authorize_redirect(request, settings.REDIRECT_URI)


def extract_token(token, db: Session):
    """Extracts information token to get user information to set in the session cookie"""
    claims = token.get("userinfo", {})
    netid = claims.get("dukeNetID")
    duke_email = claims.get("email")
    duke_affiliation = claims.get("dukePrimaryAffiliation")

    if duke_affiliation == "student":
        user_type = "player"
    elif duke_affiliation == "staff" or duke_affiliation == "faculty":
        user_type = "staff"
    else:
        user_type = None

    user = db.scalar(select(User).where(User.netid == netid))
    user_id = user.id if user else None

    return user_id, netid, duke_email, user_type


async def handle_callback(request, db):
    """Exchanges the code for acesss token, and establishes the user's session. Verifies state internally"""
    token = await oauth.duke.authorize_access_token(request)
    user_id, netid, duke_email, user_type = extract_token(token, db)

    # if user in the DB, direct them home
    if user_id:
        request.session["user_id"] = user_id
        request.session.pop("pending_signup_code", None)
        return RedirectResponse(url=HOMEPAGE)

    submitted_code = request.session.pop("pending_signup_code", None)
    current_code = get_app_config(db).registration_code

    # if the duke affilation is not valid
    if user_type is None:
        return RedirectResponse(
            url=f"{HOMEPAGE}/signup-error?reason=unsupported_affiliation"
        )

    # if user isn't using correct registration code, direct them to not invited page
    if (submitted_code is None) or (submitted_code != current_code):
        return RedirectResponse(url=f"{HOMEPAGE}/signup-error?reason=not-invited")

    # if user not in DB and have correct registration code, direct them to sign up page
    request.session["pending_netid"] = netid
    request.session["pending_duke_email"] = duke_email
    request.session["pending_user_type"] = user_type

    return RedirectResponse(url=f"{HOMEPAGE}/complete-profile")


def get_is_exec(user_id, current_start_year, db: Session):
    is_exec = (
        db.scalars(
            select(Executive).where(
                Executive.user_id == user_id,
                Executive.term_start_year == current_start_year,
            )
        ).all()
        is not None
    )
    return is_exec


def get_current_user(request, db: Session):
    """Retrieves the logged-in user's info from the session, raising error if not logged in"""
    user_id = request.session.get("user_id")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Not logged in"
        )

    user = db.scalar(select(User).where(User.id == user_id))
    is_admin = user.is_admin

    current_semester = get_app_config(db)
    current_start_year = get_term_start_year(current_semester)
    is_exec = get_is_exec(user_id, current_start_year)

    return {"id": user_id, "is_admin": is_admin, "is_exec": is_exec}


def logout(request):
    """Clears the user's session cookie"""
    request.session.clear()
    return
