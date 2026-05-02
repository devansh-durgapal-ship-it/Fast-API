from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import DateTime, String,ForeignKey

from datetime import UTC, datetime

from database import Base

class UserData(Base):
    __tablename__ = "users"
    id : Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(min_length= 1, max_length= 50, unique=True)
    name: Mapped[str|None] = mapped_column(min_length= 1, max_length= 50,default=None, nullable=True)
    email: Mapped[str] = mapped_column(unique= True)
    image: Mapped[str|None] = mapped_column(
                                        String(255),
                                        default=None,
                                        nullable=True,
                                        )
    posts: Mapped[list[PostData]] = relationship(
                                        back_populates="author",
                                        cascade="all, delete-orphan",
                                        )
    
    
class PostData(Base):
    __tablename__ = "posts"
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    id: Mapped[int] = mapped_column(primary_key=True)
    date_posted: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
    )
    title:  Mapped[str] = mapped_column(min_length= 1, max_length= 100)
    author: Mapped[UserData] = relationship(back_populates="posts")