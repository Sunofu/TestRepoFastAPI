from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.connection import get_async_session
from app.schemas.user import UserCreateSchema, UserOutSchema, UserCredentialsSchema
from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService
from app.core.logger import logger
from app.schemas.token import TokenSchema

users_router = APIRouter()

@users_router.post("/register",
                   response_model=UserOutSchema,
                   status_code=status.HTTP_201_CREATED)
async def register(user: UserCreateSchema,
                   db: AsyncSession = Depends(get_async_session)):
    """
    For register new user;
    user: SCHEME for user register request;
    db: async session dependency;
    """
    repo = UserRepository(db)
    service = UserService(repo)
    try:
        created = await service.register_user(user)
        logger.info("User registered: %s", created.username)
        return created
    except ValueError as e:
        logger.warning("Registration failed for username=%s: %s", user.username, str(e))
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception:
        logger.exception("Unexpected error during registration for username=%s", user.username)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="internal server error")


@users_router.post("/login",
                   response_model=TokenSchema)
async def login(creds: UserCredentialsSchema,
                response: Response,
                db: AsyncSession = Depends(get_async_session)):
    """
        For authorize user;
        user: SCHEME for user login request;
        db: async session dependency;
    """
    repo = UserRepository(db)
    service = UserService(repo)
    try:
        token_schema = await service.authenticate_user(creds)
        response.set_cookie(key="access_token", value=token_schema.access_token)
        return token_schema
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))