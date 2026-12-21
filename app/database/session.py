
from sqlalchemy.ext.asyncio import (create_async_engine,
                                    async_sessionmaker,
                                    AsyncSession)

from app.core.database import setting


engine = create_async_engine(
    f"postgresql+asyncpg://"
    f"{setting.USER}:{setting.PASS}@{setting.HOST}:{setting.PORT}/{setting.DB_NAME}", echo=True)

async_session = async_sessionmaker(engine, expire_on_commit=False, autoflush=False)


async def get_db():
    async with async_session() as session:
        yield session



