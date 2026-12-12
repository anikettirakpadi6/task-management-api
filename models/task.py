from sqlalchemy import String, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column
from database import Base

class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    title: Mapped[str] = mapped_column(String(100), nullable=False)

    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    priority: Mapped[str] = mapped_column(String(20), default="medium")

    status: Mapped[str] = mapped_column(String(20), default="pending")

    created_by: Mapped[str] = mapped_column(String(100), nullable=False)
