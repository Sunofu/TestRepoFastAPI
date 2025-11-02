from datetime import datetime, timedelta
from typing import Optional
import jwt
from app.core.config import settings


class PasswordHasher:
    pwd_context = settings.pwd_context

    @classmethod
    def hash_password(cls, password: str) -> str:
        return cls.pwd_context.hash(password)

    @classmethod
    def verify_password(cls, password: str, hashed: str) -> bool:
        return cls.pwd_context.verify(password, hashed)


class JWTManager:
    SECRET_KEY = settings.jwt.SECRET_KEY
    ALGORITHM = settings.jwt.ALGORITHM
    ACCESS_TOKEN_EXPIRE_MINUTES = settings.jwt.ACCESS_TOKEN_EXPIRE_MINUTES

    @classmethod
    def create_access_token(cls, subject: str, expires_delta: Optional[timedelta] = None) -> str:
        expire = datetime.utcnow() + (expires_delta or timedelta(minutes=cls.ACCESS_TOKEN_EXPIRE_MINUTES))
        payload = {"sub": subject, "exp": expire, "iat": datetime.utcnow()}
        token = jwt.encode(payload, cls.SECRET_KEY, algorithm=cls.ALGORITHM)
        return token

    @classmethod
    def verify_token(cls, token: str) -> str:
        try:
            payload = jwt.decode(token, cls.SECRET_KEY, algorithms=[cls.ALGORITHM])
            return payload.get("sub")
        except jwt.ExpiredSignatureError:
            raise ValueError("Token expired")
        except jwt.PyJWTError:
            raise ValueError("Invalid token")
