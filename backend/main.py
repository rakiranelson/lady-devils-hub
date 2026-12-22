import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.sessions import SessionMiddleware
from app.config import settings

from app.routers.events import router as events_router
from app.routers.announcements import router as announcements_router
from app.routers.auth import router as auth_router

# from app.routers.users import router as users_router
from app.routers.semesters import router as semesters_router

SESSION_COOKIE_AGE = 60 * 60 * 24 * 3

app = FastAPI()

app.include_router(events_router)
app.include_router(announcements_router)
app.include_router(auth_router)
# app.include_router(users_router)
app.include_router(semesters_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(
    SessionMiddleware,
    secret_key=settings.SESSION_KEY_SECRET,
    session_cookie="LDH_session",
    max_age=SESSION_COOKIE_AGE,
    same_site="none",
    https_only=False,  # should be true for deployed application
)

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
