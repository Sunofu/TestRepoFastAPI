from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    create_async_engine,
    AsyncEngine,
    async_sessionmaker,
)
from sqlalchemy.exc import SQLAlchemyError
from app.core.config import settings
from app.core.logger import logger


def get_async_engine() -> AsyncEngine:
    db_url = settings.db.DB_URL_asyncpg
    if not db_url.startswith("postgresql+asyncpg://"):
        raise ValueError(f"Invalid DB URL for async engine: {db_url}")

    try:
        engine = create_async_engine(
            db_url,
            echo=True,
            pool_pre_ping=True,
            pool_size=10,
            max_overflow=20,
            pool_timeout=30,
            future=True,
        )
        logger.info("Async engine successfully created")
        return engine
    except SQLAlchemyError as e:
        logger.error(f"Error creating async engine: {e}")
        raise


async_engine = get_async_engine()

AsyncSessionLocal = async_sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        try:
            yield session
        except SQLAlchemyError as e:
            logger.error(f"Database session error: {e}")
            await session.rollback()
            raise
        finally:
            await session.close()

