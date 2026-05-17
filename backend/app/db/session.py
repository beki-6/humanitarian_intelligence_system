from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base
from sqlalchemy import event

database_url = "postgresql+asyncpg://admin:admin@postgres:5432/his_db"

engine = create_async_engine(
    database_url,
    echo=True,
)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
)

Base = declarative_base()

@event.listens_for(Base.metadata, "before_create")
def insert_pgvector_extension(target, connection, **kw):
    connection.execute("CREATE EXTENSION IF NOT EXISTS vector")