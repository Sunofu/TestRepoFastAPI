from sqlalchemy import String, DateTime
from app.db.base import Base
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy.dialects.postgresql import UUID
import uuid
from datetime import datetime


class Users(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    username: Mapped[str] = mapped_column(String(50), nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, default=datetime.now())

    def __repr__(self):
        super().__repr__()
        return f"user: {self.username}, id: {self.id}"
    