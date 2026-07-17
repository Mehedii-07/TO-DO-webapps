from datetime import datetime
from typing import Optional

from sqlalchemy import String, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
class Base(DeclarativeBase):
    pass
class Todo(Base):
    __tablename__ = "todo"
    id: Mapped[int]=mapped_column(primary_key=True,autoincrement=True)
    
    title: Mapped[str] = mapped_column(String(255))

    description: Mapped[Optional[str]] = mapped_column(String(1000))

    is_completed: Mapped[bool] = mapped_column(default=False)

    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), onupdate=func.now())
