from dotenv import load_dotenv
from passlib.context import CryptContext
from pydantic_settings import BaseSettings
import os

load_dotenv()

class DbSettings(BaseSettings):
    db_user: str = os.getenv("DB_USER")
    db_pass: str = os.getenv("DB_PASSWORD")
    db_port: int = os.getenv("DB_PORT")
    db_host: str = os.getenv("DB_HOST")
    db_name: str = os.getenv("DB_NAME")
    postgres_driver: str = os.getenv("POSTGRES_DRIVER")

    @property
    def DB_URL_asyncpg(self):
        return f"postgresql+{self.postgres_driver}://{self.db_user}:{self.db_pass}@{self.db_host}:{self.db_port}/{self.db_name}"


class JWTSettings(BaseSettings):
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    SECRET_KEY: str = os.getenv("JWT_SECRET_KEY")


class APISettings(BaseSettings):
    api_v1_prefix: str = "/api/v1"


class Settings(BaseSettings):
    api: APISettings = APISettings()
    db: DbSettings = DbSettings()
    jwt: JWTSettings = JWTSettings()
    pwd_context: CryptContext = CryptContext(schemes=["argon2"], deprecated="auto")

settings = Settings()