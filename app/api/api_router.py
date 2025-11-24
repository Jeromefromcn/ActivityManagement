from fastapi import APIRouter

from app.api.routers.event_router import router as event_router
from app.api.routers.registration_router import router as registration_router
from app.api.routers.user_router import router as user_router

# from app.api.routers.statistic_router import router as statistic_router

api_router = APIRouter()
api_router.include_router(user_router)
api_router.include_router(event_router)
api_router.include_router(registration_router)
# api_router.include_router(statistic_router)
