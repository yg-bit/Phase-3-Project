"""Simple database helper for the voting app.

This file creates a SQLite database engine, a session factory,
and exposes `init_db()` which creates tables defined in `models.py`.

Beginners: `init_db()` will create a file called `voting.db` in the
project root when called.
"""

from contextlib import contextmanager
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Database URL: a local SQLite file named voting.db
DB_URL = "sqlite:///voting.db"

# Create the SQLAlchemy engine (connects to the database)
engine = create_engine(DB_URL, echo=False, future=True)

# `SessionLocal()` will give you a new session (connection) to the DB.
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)

# Base class for ORM models
Base = declarative_base()


def init_db():
    """Create all database tables defined in `models.py`.

    Call this once at first run. It will create `voting.db` in the project.
    """
    # Import models so SQLAlchemy knows about them before creating tables
    from . import models  # noqa: F401
    Base.metadata.create_all(engine)


@contextmanager
def get_session():
    """Context manager that yields a database session and closes it.

    Usage (beginner-friendly):
        with get_session() as session:
            session.add(obj)
            session.commit()
    """
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
