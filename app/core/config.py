
from sqlalchemy.orm import DeclarativeBase



class Setting(DeclarativeBase):
    URL_DB: str = "sqlite+aiosqlite:///.db_blog"


setting = Setting()

