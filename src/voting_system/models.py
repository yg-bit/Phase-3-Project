"""ORM models for the voting system.

We keep these simple for beginners. Each class represents a table:
- `Election` - the election (e.g. "Student Council 2025")
- `Candidate` - a person running in an election
- `Voter` - a registered voter (identified by email)
- `Vote` - a cast vote linking a voter -> candidate -> election
"""

from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Boolean, func
from sqlalchemy.orm import relationship
from .db import Base


class Election(Base):
    """Table: elections

    Columns:
      - id: primary key
      - name: election name
      - is_active: whether voting is allowed
    """
    __tablename__ = "elections"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False, unique=True)
    is_active = Column(Boolean, default=True)
    # relationships make it easy to access related rows in Python
    candidates = relationship("Candidate", back_populates="election", cascade="all, delete-orphan")
    votes = relationship("Vote", back_populates="election", cascade="all, delete-orphan")


class Candidate(Base):
    """Table: candidates (belongs to an election)"""
    __tablename__ = "candidates"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    election_id = Column(Integer, ForeignKey("elections.id"), nullable=False)
    election = relationship("Election", back_populates="candidates")
    votes = relationship("Vote", back_populates="candidate")


class Voter(Base):
    """Table: voters (simple name + email)"""
    __tablename__ = "voters"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    votes = relationship("Vote", back_populates="voter")


class Vote(Base):
    """Table: votes (connects voter -> candidate -> election)"""
    __tablename__ = "votes"
    id = Column(Integer, primary_key=True)
    voter_id = Column(Integer, ForeignKey("voters.id"), nullable=False)
    candidate_id = Column(Integer, ForeignKey("candidates.id"), nullable=False)
    election_id = Column(Integer, ForeignKey("elections.id"), nullable=False)
    timestamp = Column(DateTime, server_default=func.now())
    voter = relationship("Voter", back_populates="votes")
    candidate = relationship("Candidate", back_populates="votes")
    election = relationship("Election", back_populates="votes")
