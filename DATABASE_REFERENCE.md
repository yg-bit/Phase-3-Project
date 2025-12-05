# Database Reference Guide

## What's in the database?

When you run commands, data is stored in `voting.db` (a SQLite file).

## View database with SQLite CLI

```bash
# Open the database
sqlite3 voting.db

# Now you can run SQL queries:
sqlite> .tables              # see all tables
sqlite> select * from elections;
sqlite> select * from candidates;
sqlite> select * from voters;
sqlite> select * from votes;

# Example query: Who did each voter vote for?
sqlite> SELECT v.name, c.name as candidate 
        FROM votes 
        JOIN voters v ON votes.voter_id = v.id 
        JOIN candidates c ON votes.candidate_id = c.id;

# Exit SQLite
sqlite> .quit
```

## Tables Explained

### elections
```
id    | name                | is_active
------|---------------------|----------
1     | Student Council     | 1 (true)
```

### candidates
```
id    | name     | election_id
------|----------|-------------
1     | Alice    | 1
2     | Bob      | 1
```

### voters
```
id    | name       | email
------|------------|------------------
1     | Jane Doe   | jane@example.com
```

### votes
```
id    | voter_id | candidate_id | election_id | timestamp
------|----------|--------------|-------------|---------------------
1     | 1        | 1            | 1           | 2025-12-04 12:30:00
```

## Common SQL Queries

### Count votes by candidate
```sql
SELECT c.name, COUNT(v.id) as votes
FROM candidates c
LEFT JOIN votes v ON c.id = v.candidate_id
GROUP BY c.id
ORDER BY votes DESC;
```

### Show who voted in an election
```sql
SELECT DISTINCT v.name, v.email
FROM voters v
JOIN votes ON v.id = votes.voter_id
WHERE votes.election_id = 1;
```

### Show voter and their vote
```sql
SELECT 
    v.name as voter,
    c.name as candidate,
    e.name as election
FROM votes
JOIN voters v ON votes.voter_id = v.id
JOIN candidates c ON votes.candidate_id = c.id
JOIN elections e ON votes.election_id = e.id;
```

## Python + SQLAlchemy Examples

If you want to query the database from Python:

```python
from src.voting_system.db import SessionLocal
from src.voting_system.models import Election, Candidate, Voter, Vote

session = SessionLocal()

# Get election by id
election = session.query(Election).filter_by(id=1).first()
print(election.name)

# Get all candidates in an election
candidates = election.candidates
for c in candidates:
    print(f"- {c.name}")

# Count votes for a candidate
vote_count = session.query(Vote).filter_by(candidate_id=1).count()
print(f"Votes: {vote_count}")

# Get all votes cast
all_votes = session.query(Vote).all()
for vote in all_votes:
    print(f"Voter {vote.voter.name} voted for {vote.candidate.name}")

session.close()
```

## Reset Database

Remove all data:

```bash
rm voting.db
python -m src.voting_system init
```

This creates a fresh, empty database.

## Troubleshooting

**"Error: table votes is empty"**
- Normal! You need to cast votes first: `python -m src.voting_system cast-vote ...`

**"sqlite3 command not found"**
- On Ubuntu: `sudo apt-get install sqlite3`
- On macOS: `brew install sqlite`
- Or skip this and just use the CLI commands instead

**"Error: attempts to write to a readonly database"**
- Make sure `voting.db` is in the project root (not somewhere else)
- Make sure the file has write permissions: `chmod 644 voting.db`
