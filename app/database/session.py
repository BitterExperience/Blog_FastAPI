
from sqlalchemy.ext.asyncio import (create_async_engine,
                                    async_sessionmaker,
                                    AsyncSession)


engine = create_async_engine("sqlite+aiosqlite://", echo=True)

async_session = async_sessionmaker(engine, expire_on_commit=False, autoflush=False)


async def get_db():
    async with async_session() as session:
        yield session



