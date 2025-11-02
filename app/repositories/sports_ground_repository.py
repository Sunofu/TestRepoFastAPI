from typing import Optional
from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError
from app.repositories.base import IRepository
from app.models.sports_ground import SportsGround
from app.core.logger import logger


class SportsGroundRepository(IRepository[SportsGround]):

    def __init__(self, session: AsyncSession):
        super().__init__(session)

    async def add(self, entity: SportsGround) -> SportsGround:
        try:
            self._session.add(entity)
            await self._session.commit()
            await self._session.refresh(entity)
            logger.info(f"SportsGround added: id={entity.id}, name={entity.name}")
            return entity
        except SQLAlchemyError:
            await self._session.rollback()
            logger.exception(f"Database error when adding SportsGround: {entity}")
            raise
        except Exception:
            await self._session.rollback()
            logger.exception(f"Unexpected error when adding SportsGround: {entity}")
            raise

    async def get(self, entity_id: int) -> Optional[SportsGround]:
        try:
            result = await self._session.execute(
                select(SportsGround).where(SportsGround.id == entity_id)
            )
            ground = result.scalar_one_or_none()
            logger.debug(f"SportsGround fetched: {ground}")
            return ground
        except SQLAlchemyError:
            logger.exception(f"Database error when fetching SportsGround id={entity_id}")
            raise
        except Exception:
            logger.exception(f"Unexpected error when fetching SportsGround id={entity_id}")
            raise

    async def delete(self, entity_id: int) -> None:
        try:
            await self._session.execute(
                delete(SportsGround).where(SportsGround.id == entity_id)
            )
            await self._session.commit()
            logger.info(f"SportsGround deleted: id={entity_id}")
        except SQLAlchemyError:
            await self._session.rollback()
            logger.exception(f"Database error when deleting SportsGround id={entity_id}")
            raise
        except Exception:
            await self._session.rollback()
            logger.exception(f"Unexpected error when deleting SportsGround id={entity_id}")
            raise

    async def get_filtered(
        self,
        location: str | None = None,
        ground_type: str | None = None
    ) -> list[SportsGround]:
        try:
            query = select(SportsGround)
            if location:
                query = query.where(SportsGround.location == location)
            if ground_type:
                query = query.where(SportsGround.type == ground_type)

            result = await self._session.execute(query)
            grounds = result.scalars().all()
            logger.debug(f"Fetched {len(grounds)} sports grounds (location={location}, type={ground_type})")
            return grounds
        except SQLAlchemyError:
            logger.exception("Database error when fetching filtered sports grounds")
            raise
        except Exception:
            logger.exception("Unexpected error when fetching filtered sports grounds")
            raise

    async def get_all_active(self) -> list[SportsGround]:
        try:
            result = await self._session.execute(
                select(SportsGround).where(SportsGround.is_active.is_(True))
            )
            grounds = result.scalars().all()
            logger.debug(f"Fetched {len(grounds)} active sports grounds")
            return grounds
        except SQLAlchemyError:
            logger.exception("Database error when fetching all active sports grounds")
            raise
        except Exception:
            logger.exception("Unexpected error when fetching all active sports grounds")
            raise
