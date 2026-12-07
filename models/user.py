from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from datetime import datetime

from app.database.db_main import Base


class User(Base):
    username: Mapped[str] = mapped_column(String(100), unique=True)
    email: Mapped[str] = mapped_column(String(150), unique=True)
    data_at: Mapped[datetime]