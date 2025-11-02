from datetime import date
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from app.models.stats import SportsGroundStats
from app.db.connection import AsyncSessionLocal
from app.repositories.sports_ground_repository import SportsGroundRepository
from app.schemas.sports_ground import SportsGroundSchema
from app.core.logger import logger


async def update_statistics(repo: SportsGroundRepository) -> None:
    today = date.today()

    try:
        grounds_raw = await repo.get_filtered()
        grounds: list[SportsGroundSchema] = [
            SportsGroundSchema.model_validate(g) for g in grounds_raw
        ]
        logger.info(f"Fetched {len(grounds)} grounds for statistics.")
    except Exception:
        logger.exception("Failed to fetch sports grounds for statistics.")
        return

    stats: dict[tuple[str, str], int] = {}
    for g in grounds:
        key = (g.location, g.type)
        stats[key] = stats.get(key, 0) + 1

    try:
        async with AsyncSessionLocal() as session:
            async with session.begin():
                for (location, g_type), count in stats.items():
                    stmt = select(SportsGroundStats).where(
                        SportsGroundStats.stat_date == today,
                        SportsGroundStats.location == location,
                        SportsGroundStats.type == g_type
                    )
                    result = await session.execute(stmt)
                    stat: SportsGroundStats | None = result.scalar_one_or_none()

                    if stat:
                        stat.count = count
                        logger.debug(f"Updated statistics for {location} / {g_type}: {count}")
                    else:
                        stat = SportsGroundStats(
                            stat_date=today,
                            location=location,
                            type=g_type,
                            count=count
                        )
                        session.add(stat)
                        logger.debug(f"Added statistics for {location} / {g_type}: {count}")

        logger.info(f"Statistics for {today} successfully updated.")
    except SQLAlchemyError:
        logger.exception("Database error occurred while updating sports ground statistics.")
    except Exception as e:
        logger.exception(f"Unexpected error occurred while updating sports ground statistics: {e}")
