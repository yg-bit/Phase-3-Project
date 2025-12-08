# This is the database stuff for the voting app
# It sets up the database and lets us talk to it

from contextlib import contextmanager
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from collections import defaultdict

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
    from .models import Election, Candidate, Voter, Vote  # noqa: F401
    Base.metadata.create_all(engine)


@contextmanager
def get_session():
    # Get a database session and close it when done
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()


def calculate_results(election_id):
    session = SessionLocal()
    try:
        candidates = session.query(Candidate).filter_by(election_id=election_id).all()
        if not candidates:
            return "No candidates found."

        candidate_names = {c.id: c.name for c in candidates}
        results = []

        for c in candidates:
            count = session.query(Vote).filter_by(candidate_id=c.id).count()
            results.append(f"{candidate_names[c.id]}: {count} votes")

        return "\n".join(results)

    finally:
        session.close()
