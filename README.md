# Voting System

This is a simple voting app I made for my class. It lets you create elections, add candidates, register voters, and cast votes. Built with Python and SQLAlchemy.

## Quick Setup

1. Go to the project folder:
   ```bash
   cd /home/james-isaiah/Development/code/se-prep/phase-3/Phase-3-Project-Final
   ```

2. Set up virtual environment:
   ```bash
   python3 -m venv .venv
   . .venv/bin/activate
   ```

3. Install stuff:
   ```bash
   pip install sqlalchemy click tabulate
   ```

4. Create the database:
   ```bash
   python -m src.voting_system init
   ```

## How to Use

Create an election:
```bash
python -m src.voting_system create-election "Class President"
```

Add candidates:
```bash
python -m src.voting_system add-candidate 1 "Alice"
python -m src.voting_system add-candidate 1 "Bob"
```

Register voters:
```bash
python -m src.voting_system register-voter "John Doe" john@example.com
```

Vote:
```bash
python -m src.voting_system cast-vote --voter john@example.com --ranks 1,2
```

See results:
```bash
python -m src.voting_system results 1
```

## Commands

- `init` - Set up database
- `create-election "Name"` - Make new election
- `add-candidate ELECTION_ID "Name"` - Add someone to vote for
- `register-voter "Name" email@example.com` - Sign up to vote
- `cast-vote --voter email --ranks 1,2,3` - Vote with rankings
- `results ELECTION_ID` - Show who won
- `list-elections` - See all elections
- `list-candidates ELECTION_ID` - See candidates

## Files

- `src/voting_system/cli.py` - The commands
- `src/voting_system/models.py` - Database tables
- `src/voting_system/db.py` - Database connection
- `voting.db` - The data file

## Notes

- Run everything from the project root
- Activate venv each time: `. .venv/bin/activate`
- For ranked choice voting, list candidate IDs in order like 1,2,3
- Use --help for more info on commands
