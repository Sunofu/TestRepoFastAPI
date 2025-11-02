from sqlalchemy import Integer, String, Date
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base

class SportsGroundStats(Base):
    __tablename__ = "sports_grounds_stats"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    stat_date: Mapped[Date] = mapped_column(Date, nullable=False)
    location: Mapped[str] = mapped_column(String, nullable=False)
    type: Mapped[str] = mapped_column(String, nullable=False)
    count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

