from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.database.db_main import Base



class Tweet(Base):
    content: Mapped[str] = mapped_column(String(1000))

    author_id = Mapped[int] = mapped_column(ForeignKey("user.id", ondelete="CASCADE"))