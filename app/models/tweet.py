from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from datetime import datetime

from app.database.db_main import Base



class Tweet(Base):
    content: Mapped[str] = mapped_column(String(1000))
    like: Mapped[int] = mapped_column(default=0)
    created_at: Mapped[datetime] = mapped_column(default=datetime.now)
    updated_at: Mapped[datetime] = mapped_column(default=datetime.now)
    author_id: Mapped[int] = mapped_column(ForeignKey("user.id", ondelete="CASCADE"))