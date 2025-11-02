from fastapi import APIRouter, Depends
from app.core.config import settings
from app.api.routes_users import users_router
from app.api.routes_sports_ground import sports_ground_router
from app.dependencies.auth import get_current_user_id

router = APIRouter(prefix=settings.api.api_v1_prefix)

router.include_router(users_router,
                      prefix="/users",
                      tags=["Users"])

router.include_router(sports_ground_router,
                      prefix="/grounds",
                      tags=["Grounds"],
                      dependencies=[Depends(get_current_user_id)])
