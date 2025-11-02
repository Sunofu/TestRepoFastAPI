from fastapi import HTTPException, status, Cookie
from app.core.security import JWTManager

async def get_current_user_id(access_token: str = Cookie(default=None)) -> str:
    """Dependency for verify token"""
    if access_token is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing authentification token")
    try:
        user_id = JWTManager.verify_token(access_token)
        if not user_id:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
        return user_id
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))
