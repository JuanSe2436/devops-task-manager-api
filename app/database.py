"""Database engine, session factory, ORM model, and get_db dependency."""

from __future__ import annotations

import os
from collections.abc import Generator

from sqlalchemy import Boolean, Column, Integer, String, create_engine
from sqlalchemy.orm import Session, declarative_base, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./tasks.db")


def _ensure_sqlite_directory(database_url: str) -> None:
    """Create the parent directory for SQLite file databases when needed."""
    if not database_url.startswith("sqlite:///") or database_url == "sqlite:///:memory:":
        return

    sqlite_path = database_url.removeprefix("sqlite:///")
    directory = os.path.dirname(sqlite_path)

    if directory:
        os.makedirs(directory, exist_ok=True)


def _connect_args(database_url: str) -> dict[str, bool]:
    """Return driver-specific connection arguments."""
    if database_url.startswith("sqlite"):
        return {"check_same_thread": False}
    return {}


_ensure_sqlite_directory(DATABASE_URL)

engine = create_engine(DATABASE_URL, connect_args=_connect_args(DATABASE_URL))
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class TaskDB(Base):
    """SQLAlchemy ORM model for persisted tasks."""

    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(String(500), nullable=True)
    completed = Column(Boolean, default=False)


def get_db() -> Generator[Session, None, None]:
    """Yield one database session per request and close it afterwards."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

