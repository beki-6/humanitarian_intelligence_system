from sqlalchemy.orm import Mapped, mapped_column
from app.db.session import Base

class DisasterEvent(Base):
    __tablename__ = "disaster_events"

    id: Mapped[int] = mapped_column(primary_key=True)
    event_type: Mapped[str]
    severity: Mapped[float]
    latitude: Mapped[float]
    longitude: Mapped[float]