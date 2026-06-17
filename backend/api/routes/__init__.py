from fastapi import APIRouter
from . import users, assistant

api_router = APIRouter()

api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(assistant.router, prefix="/assistant", tags=["assistant"])

# Placeholder for future routes
# from . import research, academic, etc.
