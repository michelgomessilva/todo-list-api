"""SQLAlchemy ORM model for the tasks table."""

from datetime import datetime

from sqlalchemy import Boolean, DateTime, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class TodoTable(Base):
    """Representa a tabela 'tasks' no banco de dados."""

    # __tablename__ define o nome real da tabela no PostgreSQL.
    __tablename__ = "tasks"
    __table_args__ = {"schema": "todo_list"}

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(String(500), default="")
    is_completed: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
