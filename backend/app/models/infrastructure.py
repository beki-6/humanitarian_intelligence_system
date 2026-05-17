from geoalchemy2 import Geometry

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.db.session import Base

class Infrastructure(Base):

    __tablename__ = "infrastructure"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    name: Mapped[str]

    infrastructure_type: Mapped[str]

    geometry = mapped_column(
        Geometry(
            geometry_type="POINT",
            srid=4326
        )
    )