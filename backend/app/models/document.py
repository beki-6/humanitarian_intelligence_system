from pgvector.sqlalchemy import Vector

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.db.session import Base

class HumanitarianDocument(Base):

    __tablename__ = "documents"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    title: Mapped[str]

    content: Mapped[str]

    embedding = mapped_column(
        Vector(384)
    )