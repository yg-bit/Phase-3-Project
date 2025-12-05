# Voting System CLI + ORM (Phase 3 Project)

Simple CLI application demonstrating a voting system using SQLAlchemy ORM and Click.

## Getting started (beginner-friendly)

I recommend using a simple virtual environment with `venv`. Follow these exact steps in your terminal.

### Step 1) Open a terminal and go to the project folder:

```bash
cd /home/james-isaiah/Development/code/se-prep/phase-3/Phase-3-Project-Final
```

### Step 2) Create and activate a virtual environment:

```bash
python3 -m venv .venv
. .venv/bin/activate
```

### Step 3) Install the required packages:

```bash
pip install --upgrade pip setuptools wheel
pip install sqlalchemy click tabulate
```

### Step 4) Initialize the database:

```bash
python -m src.voting_system init
```

You should see: Database created: `voting.db`

## Example Usage (copy and paste each command)

```bash
# Create an election
python -m src.voting_system create-election "Student Council"

# Add candidates (use the election id from above, usually 1)
python -m src.voting_system add-candidate 1 "Alice"
python -m src.voting_system add-candidate 1 "Bob"

# Register a voter
python -m src.voting_system register-voter "Jane Doe" jane@example.com

# List elections
python -m src.voting_system list-elections

# List candidates for election 1
python -m src.voting_system list-candidates 1

# Cast a vote (voter email + candidate id)
python -m src.voting_system cast-vote --voter jane@example.com --candidate-id 1

# See results for election 1
python -m src.voting_system results 1
```

## Reset (start fresh)

If you want to delete all data and start over:

```bash
rm voting.db
python -m src.voting_system init
```

## Notes

- Always run commands from the project root directory.
- If you exit the terminal, remember to activate the venv again: `. .venv/bin/activate`
- Commands are case-sensitive (use lowercase for command names).
- Use `--help` on any command to see options: `python -m src.voting_system create-election --help`

## Project structure

- `src/voting_system/` — package containing CLI and ORM models
  - `cli.py` — command-line commands
  - `models.py` — database tables (Election, Candidate, Voter, Vote)
  - `db.py` — database setup
  - `__main__.py` — entry point
- `Pipfile` — optional Pipenv manifest
- `.gitignore` — files to ignore in git
