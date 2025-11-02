from pydantic import BaseModel, ConfigDict
from datetime import datetime
from app.enums import GroundsTypeEnum, LocationEnum


class CreateSportsGroundSchema(BaseModel):
    name: str
    location: LocationEnum
    type: GroundsTypeEnum
    latitude: float | None = None
    longitude: float | None = None

class SportsGroundSchema(BaseModel):
    id: int
    name: str
    location: str
    type: str
    latitude: float | None = None
    longitude: float | None = None
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
        strict=True,
    )

class SportsGroundFilterSchema(BaseModel):
    location: LocationEnum | None = None
    type: GroundsTypeEnum | None = None
