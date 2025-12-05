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


def calculate_rcv_results(election_id):
    session = SessionLocal()
    try:
        votes = session.query(Vote).filter_by(election_id=election_id).all()
        if not votes:
            return "No votes found."

        candidates = session.query(Candidate).filter_by(election_id=election_id).all()
        candidate_ids = [c.id for c in candidates]
        candidate_names = {c.id: c.name for c in candidates}

        total_votes = len(votes)
        active_candidates = set(candidate_ids)

        round_num = 1
        results = []

        while len(active_candidates) > 1:
            tally = defaultdict(int)
            for vote in votes:
                for rank in range(1, 6):
                    candidate_id = getattr(vote, f'rank_{rank}_candidate_id')
                    if candidate_id and candidate_id in active_candidates:
                        tally[candidate_id] += 1
                        break

            for candidate_id, votes_count in tally.items():
                if votes_count > total_votes / 2:
                    results.append(f"Round {round_num}: {candidate_names[candidate_id]} wins with {votes_count} votes ({votes_count/total_votes*100:.1f}%)")
                    return "\n".join(results)

            round_results = f"Round {round_num}:"
            for candidate_id in sorted(active_candidates, key=lambda x: tally.get(x, 0), reverse=True):
                round_results += f" {candidate_names[candidate_id]}: {tally.get(candidate_id, 0)}"
            results.append(round_results)

            if tally:
                min_votes = min(tally.values())
                to_eliminate = [cid for cid, v in tally.items() if v == min_votes]
                eliminated = to_eliminate[0]
                active_candidates.remove(eliminated)
                results.append(f"Eliminated: {candidate_names[eliminated]}")
            else:
                break

            round_num += 1

        if active_candidates:
            winner = list(active_candidates)[0]
            results.append(f"Round {round_num}: {candidate_names[winner]} wins by default")
        else:
            results.append("No winner")

        return "\n".join(results)

    finally:
        session.close()
