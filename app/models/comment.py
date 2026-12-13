from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column


from app.database.db_main import Base

class Comment(Base):
    text: Mapped[str] = mapped_column(String(200))
    block_id: Mapped[int] = mapped_column(ForeignKey("block.id", ondelete="CASCADE"))
    author_id: Mapped[int] = mapped_column(ForeignKey("user.id", ondelete="CASCADE"))