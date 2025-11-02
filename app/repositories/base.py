from abc import ABC, abstractmethod
from typing import Any, Optional, TypeVar, Generic
from sqlalchemy.ext.asyncio import AsyncSession

T = TypeVar("T")

class IRepository(ABC, Generic[T]):

    def __init__(self, session: AsyncSession):
        self._session = session

    @abstractmethod
    async def add(self, entity: T) -> T:
        pass

    @abstractmethod
    async def get(self, entity_id: Any) -> Optional[T]:
        pass

    @abstractmethod
    async def delete(self, entity_id: Any) -> None:
        pass
