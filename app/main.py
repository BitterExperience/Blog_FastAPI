import uvicorn
from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.core.config import setting
from app.api.v1.routers import router as router_user
from app.database.db_main import Base


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with setting.engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


app = FastAPI(lifespan=lifespan)
app.include_router(router_user)



if __name__ == '__main__':
    uvicorn.run("main:app", reload=True)