from geoalchemy2 import Geometry

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.db.session import Base

class Region(Base):

    __tablename__ = "regions"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    name: Mapped[str]

    geometry = mapped_column(
        Geometry(
            geometry_type="MULTIPOLYGON",
            srid=4326
        )
    )