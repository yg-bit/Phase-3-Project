# Models for the voting system

from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Boolean, func
from sqlalchemy.orm import relationship
from .db import Base


class Election(Base):
    __tablename__ = "elections"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False, unique=True)
    is_active = Column(Boolean, default=True)
    candidates = relationship("Candidate", back_populates="election", cascade="all, delete-orphan")
    votes = relationship("Vote", back_populates="election", cascade="all, delete-orphan")


class Candidate(Base):
    __tablename__ = "candidates"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    election_id = Column(Integer, ForeignKey("elections.id"), nullable=False)
    election = relationship("Election", back_populates="candidates")


class Voter(Base):
    __tablename__ = "voters"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    votes = relationship("Vote", back_populates="voter")


class Vote(Base):
    __tablename__ = "votes"
    id = Column(Integer, primary_key=True)
    voter_id = Column(Integer, ForeignKey("voters.id"), nullable=False)
    election_id = Column(Integer, ForeignKey("elections.id"), nullable=False)
    rank_1_candidate_id = Column(Integer, ForeignKey("candidates.id"), nullable=True)
    rank_2_candidate_id = Column(Integer, ForeignKey("candidates.id"), nullable=True)
    rank_3_candidate_id = Column(Integer, ForeignKey("candidates.id"), nullable=True)
    rank_4_candidate_id = Column(Integer, ForeignKey("candidates.id"), nullable=True)
    rank_5_candidate_id = Column(Integer, ForeignKey("candidates.id"), nullable=True)
    timestamp = Column(DateTime, server_default=func.now())
    voter = relationship("Voter", back_populates="votes")
    election = relationship("Election", back_populates="votes")
