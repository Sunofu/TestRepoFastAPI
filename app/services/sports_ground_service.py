from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError
from app.models.sports_ground import SportsGround
from app.repositories.sports_ground_repository import SportsGroundRepository
from app.schemas.sports_ground import CreateSportsGroundSchema, SportsGroundSchema
from app.core.logger import logger

class SportsGroundService:
    def __init__(self, repo: SportsGroundRepository):
        self._repo = repo

    async def add_ground(self, data: CreateSportsGroundSchema) -> SportsGroundSchema:
        try:
            ground = SportsGround(
                name=data.name,
                location=data.location.value,
                type=data.type.value,
                latitude=data.latitude,
                longitude=data.longitude
            )
            entity = await self._repo.add(ground)
            logger.info(f"User added sports ground '{entity.name}' at location '{entity.location}'")
            return SportsGroundSchema.model_validate(entity)
        except SQLAlchemyError:
            logger.exception("Database error while adding sports ground")
            raise HTTPException(status_code=500, detail="Database error while adding sports ground")
        except Exception:
            logger.exception("Unexpected error while adding sports ground")
            raise HTTPException(status_code=500, detail="Unexpected error while adding sports ground")

    async def get_grounds(
        self,
        location: str | None = None,
        ground_type: str | None = None
    ) -> list[SportsGroundSchema]:
        try:
            grounds = await self._repo.get_filtered(location, ground_type)
            return [SportsGroundSchema.model_validate(ground) for ground in grounds]
        except SQLAlchemyError:
            logger.exception("Database error while fetching sports grounds")
            raise HTTPException(status_code=500, detail="Database error while fetching sports grounds")
        except Exception:
            logger.exception("Unexpected error while fetching sports grounds")
            raise HTTPException(status_code=500, detail="Unexpected error while fetching sports grounds")
