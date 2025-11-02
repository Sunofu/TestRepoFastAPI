from fastapi import APIRouter, Depends, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.connection import get_async_session
from app.repositories.sports_ground_repository import SportsGroundRepository
from app.services.sports_ground_service import SportsGroundService
from app.schemas.sports_ground import CreateSportsGroundSchema, SportsGroundSchema, SportsGroundFilterSchema
from app.tasks.grounds_statistics import update_statistics

sports_ground_router = APIRouter()

@sports_ground_router.post("/", response_model=SportsGroundSchema)
async def create_ground(
    data: CreateSportsGroundSchema,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_async_session),
):
    """
        For create new sports ground
    """
    repo = SportsGroundRepository(db)
    service = SportsGroundService(repo)
    ground = await service.add_ground(data)
    background_tasks.add_task(update_statistics, repo)
    return ground


@sports_ground_router.get("/", response_model=list[SportsGroundSchema])
async def list_grounds(
    filters: SportsGroundFilterSchema = Depends(),
    db: AsyncSession = Depends(get_async_session),
):
    """
        For getting all sports grounds with filters(location, ground_type)
    """
    repo = SportsGroundRepository(db)
    service = SportsGroundService(repo)
    return await service.get_grounds(
        location=filters.location.value if filters.location else None,
        ground_type=filters.type.value if filters.type else None
    )