from typing import Optional
from sqlalchemy import select
from app.models.user import Users
from app.repositories.base import IRepository
from app.core.logger import logger

class UserRepository(IRepository[Users]):
    async def get_by_username(self, username: str) -> Optional[Users]:
        stmt = select(Users).where(Users.username == username)
        result = await self._session.execute(stmt)
        return result.scalar_one_or_none()

    async def add(self, entity: Users) -> Users:
        self._session.add(entity)
        await self._session.commit()
        await self._session.refresh(entity)
        logger.debug(f"User added: {entity.username}")
        return entity

    async def get(self, entity_id):
        stmt = select(Users).where(Users.id == entity_id)
        result = await self._session.execute(stmt)
        return result.scalar_one_or_none()

    async def delete(self, entity_id):
        user = await self.get(entity_id)
        if user:
            await self._session.delete(user)
            await self._session.commit()
