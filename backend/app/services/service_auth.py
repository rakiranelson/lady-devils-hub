from authlib.integrations.starlette_client import OAuth
from fastapi import HTTPException, status
from fastapi.responses import RedirectResponse

from datetime import datetime
from app.core.timezone import LOCAL_TZ

from app.config import settings
from models.app_config import get_app_config
from utils.util_auth import *

oauth = OAuth()
oauth.register(
    name="duke",
    client_id=settings.DUKE_CLIENT_ID,
    client_secret=settings.DUKE_CLIENT_SECRET,
    authorize_url=settings.DUKE_AUTHORIZATION_URL,
    access_token_url=settings.DUKE_TOKEN_URL,
    client_kwargs={"scope": "openid"},
)

HOMEPAGE = settings.ALLOWED_ORIGINS[0]


async def login(request, reg_code):
    """Redirects the browser to Duke's login page, or skips if the user already logged in"""
    if request.session.get("user_id"):
        return RedirectResponse(url=HOMEPAGE)
    if reg_code:
        request.session["pending_signup_code"] = reg_code
    return await oauth.duke.authorize_redirect(request, settings.REDIRECT_URI)


async def handle_callback(request, db):
    """Exchanges the code for acesss token, and establishes the user's session. Verifies state internally"""
    token = await oauth.duke.authorize_access_token(request)
    netid, user_id = extract_token(token, db)

    # if user in the DB, direct them home
    if user_id:
        request.session["user_id"] = user_id
        request.session.pop("pending_signup_code", None)
        return RedirectResponse(url=HOMEPAGE)

    submitted_code = request.session.pop("pending_signup_code", None)
    current_code = get_app_config(db).registration_code

    # if user isn't using correct registration code, direct them to not invited page
    if (submitted_code is not None) or (submitted_code != current_code):
        NOT_INVITED_PAGE = HOMEPAGE + "/not-invited"
        return RedirectResponse(url=NOT_INVITED_PAGE)

    # if user not in DB and have correct registration code, direct them to sign up page
    request.session["pending_netid"] = netid
    SIGN_UP_PAGE = HOMEPAGE + "/complete-profile"
    return RedirectResponse(url=SIGN_UP_PAGE)


def get_current_user(request, db: Session):
    """Retrieves the logged-in user's info from the session, raising error if not logged in"""
    user_id = request.session.get("user_id")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Not logged in"
        )

    user = db.scalar(select(User).where(User.id == user_id))
    is_admin = user.is_admin

    today = datetime.now(LOCAL_TZ).date()
    current_start_year = get_current_term_start_year(today)
    is_exec = get_is_exec(user_id, current_start_year)

    return {"user_id": user_id, "is_admin": is_admin, "is_exec": is_exec}


def logout(request):
    """Clears the user's session cookie"""
    request.session.clear()
    return
