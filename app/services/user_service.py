from app.repositories.user_repository import UserRepository
from app.core.security import PasswordHasher, JWTManager
from app.schemas.token import TokenSchema
from app.schemas.user import UserCreateSchema, UserOutSchema, UserCredentialsSchema
from app.models.user import Users
from app.core.logger import logger
from datetime import datetime


class UserService:
    def __init__(self, repo: UserRepository, hasher: PasswordHasher | None = None):
        self._repo = repo
        self._hasher = hasher or PasswordHasher()

    async def register_user(self, data: UserCreateSchema) -> UserOutSchema:
        existing = await self._repo.get_by_username(data.username)
        if existing:
            raise ValueError("username already exists")

        password_hash = self._hasher.hash_password(data.password)
        user = Users(username=data.username, password_hash=password_hash, created_at=datetime.now())

        saved = await self._repo.add(user)
        logger.info(f"User registered: {saved.username}")
        return UserOutSchema.model_validate(saved)

    async def authenticate_user(self, data: UserCredentialsSchema) -> TokenSchema:
        user = await self._repo.get_by_username(data.username)
        if not user:
            logger.warning(f"Failed login attempt: user {data.username} not found")
            raise ValueError("Invalid username or password")

        if not self._hasher.verify_password(data.password, user.password_hash):
            logger.warning(f"Failed login attempt: wrong password for {data.username}")
            raise ValueError("Invalid username or password")

        access_token = JWTManager.create_access_token(subject=str(user.id))
        logger.info(f"User logged in: {data.username}")
        return TokenSchema(access_token=access_token, token_type="bearer")
