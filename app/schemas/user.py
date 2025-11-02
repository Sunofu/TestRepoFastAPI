from pydantic import BaseModel, ConfigDict, Field
from uuid import UUID
from datetime import datetime


class UserCreateSchema(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=8, max_length=50)

class UserOutSchema(BaseModel):
    id: UUID
    username: str
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
        strict=True,
    )

class UserCredentialsSchema(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(max_length=50)
