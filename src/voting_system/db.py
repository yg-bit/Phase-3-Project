# This is the database stuff for the voting app
# It sets up the database and lets us talk to it

from contextlib import contextmanager
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Database file
DB_URL = "sqlite:///voting.db"

# Connect to the database
engine = create_engine(DB_URL, echo=False, future=True)

# Make sessions for database stuff
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)

# Base for models
Base = declarative_base()


def init_db():
    # Make the database tables
    from . import models  # noqa: F401
    Base.metadata.create_all(engine)


@contextmanager
def get_session():
    # Get a database session and close it when done
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
