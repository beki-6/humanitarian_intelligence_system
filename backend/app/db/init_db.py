from app.db.session import engine, Base
from sqlalchemy import text

async def init_db():
    async with engine.begin() as conn:
        print("Initializing database extensions...")
        await conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
        await conn.execute(text("CREATE EXTENSION IF NOT EXISTS postgis")) 

        print("Creating database tables...")
        await conn.run_sync(Base.metadata.create_all)
        
    print("Database initialization complete.")