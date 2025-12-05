# Voting System Project — Complete Guide

Hey! This is my voting system CLI built with Python, SQLAlchemy ORM, and Click. It's a beginner-friendly app that lets you create elections, add candidates, register voters, and cast votes. Everything runs from the command line.

## TL;DR (copy and paste all of this)

Open your terminal and run these commands from the project folder:

```bash
# 1. Go to project folder
cd /home/james-isaiah/Development/code/se-prep/phase-3/Phase-3-Project-Final

# 2. Set up the virtual environment (one time only)
python3 -m venv .venv
. .venv/bin/activate

# 3. Install packages (one time only)
pip install --upgrade pip setuptools wheel
pip install sqlalchemy click tabulate

# 4. Initialize database
python -m src.voting_system init

# 5. Try these commands
python -m src.voting_system create-election "My Election"
python -m src.voting_system add-candidate 1 "Person A"
python -m src.voting_system add-candidate 1 "Person B"
python -m src.voting_system register-voter "My Name" myemail@example.com
python -m src.voting_system cast-vote --voter myemail@example.com --candidate-id 1
python -m src.voting_system results 1
```

## Full Setup (step-by-step)

I recommend using a simple virtual environment with `venv`. Follow these exact steps in your terminal.

### Step 1: Open a terminal and go to the project folder

```bash
cd /home/james-isaiah/Development/code/se-prep/phase-3/Phase-3-Project-Final
```

### Step 2: Create and activate a virtual environment

```bash
python3 -m venv .venv
. .venv/bin/activate
```

### Step 3: Install the required packages

```bash
pip install --upgrade pip setuptools wheel
pip install sqlalchemy click tabulate
```

### Step 4: Initialize the database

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

## Key Commands

| Command | Example | What it does |
|---------|---------|-------------|
| `init` | `python -m src.voting_system init` | Create the database |
| `create-election` | `python -m src.voting_system create-election "President"` | Create an election |
| `add-candidate` | `python -m src.voting_system add-candidate 1 "Alice"` | Add someone to vote for |
| `register-voter` | `python -m src.voting_system register-voter "John" john@example.com` | Register to vote |
| `cast-vote` | `python -m src.voting_system cast-vote --voter john@example.com --candidate-id 1` | Vote! |
| `results` | `python -m src.voting_system results 1` | See who is winning |
| `list-elections` | `python -m src.voting_system list-elections` | See all elections |
| `list-candidates` | `python -m src.voting_system list-candidates 1` | See all candidates |

## If you exit the terminal and come back later

Just run this to re-activate:

```bash
cd /home/james-isaiah/Development/code/se-prep/phase-3/Phase-3-Project-Final
. .venv/bin/activate
```

Then you can run any commands again.

## Reset (start fresh)

If you want to delete all data and start over:

```bash
rm voting.db
python -m src.voting_system init
```

## Get help for a command

```bash
python -m src.voting_system init --help
python -m src.voting_system create-election --help
```

## Notes

- Always run commands from the project root directory.
- If you exit the terminal, remember to activate the venv again: `. .venv/bin/activate`
- Commands are case-sensitive (use lowercase for command names).
- Use `--help` on any command to see options: `python -m src.voting_system create-election --help`

## What's in the project?

- **`src/voting_system/cli.py`** — the commands (read the file to see what each one does)
- **`src/voting_system/models.py`** — the tables: Election, Candidate, Voter, Vote
- **`src/voting_system/db.py`** — how we connect to the database
- **`voting.db`** — the actual data file (created when you run `init`)
- **`.venv/`** — where Python packages live (hidden by default, safe to ignore)

## Project Files

### Main Application
```
src/voting_system/
├── __init__.py          # Package definition
├── __main__.py          # Entry point (makes `python -m src.voting_system` work)
├── cli.py               # All commands (create-election, cast-vote, etc.)
├── models.py            # Database tables (Election, Candidate, Voter, Vote)
└── db.py                # Database setup and initialization
```

### Configuration & Documentation
```
Pipfile                 # Dependencies (sqlalchemy, click, tabulate)
.gitignore              # Files to ignore in git
README.md               # Main setup guide (you're reading this!)
QUICKSTART.md           # TL;DR copy-paste commands
LEARNING_GOALS.md       # What you learned & grading rubric alignment
DATABASE_REFERENCE.md   # How to query the database directly
```

### Generated
```
voting.db               # SQLite database (created when you run `init`)
.venv/                  # Virtual environment (created by python3 -m venv)
```

## Learning Goals Met

### CLI Application for Real-World Problem
- Solves voting problem (elections, candidates, voters, votes)
- User-friendly error messages
- Help available on every command (`--help`)
- Input validation (prevents double-voting)

### SQLAlchemy ORM with 3+ Related Tables
- **Elections** table: stores elections
- **Candidates** table: linked to elections (many:one)
- **Voters** table: stores voters
- **Votes** table: links voters→candidates→elections (the relationship hub)
- Uses foreign keys and cascading deletes

### Virtual Environment (Pipenv + venv)
- `Pipfile` declares dependencies
- Can be reproduced with `pipenv install`
- Also works with plain `venv` for beginners

### Proper Package Structure
- Organized under `src/voting_system/`
- Each module has a clear responsibility
- Runnable as `python -m src.voting_system`
- Follows Python packaging best practices

### Lists, Dicts, Tuples
- **Lists**: `relationships` in models (e.g., `election.candidates`)
- **Tuples**: rows passed to `tabulate()` function
- **Dicts**: query results behave like dictionaries

## Database Schema

```
Elections (1)
    ├── (1:N) Candidates
    │       └── (1:N) Votes
    │
    └── (1:N) Votes
            ├── (N:1) Voters
            └── (N:1) Candidates

Voters (1)
    └── (1:N) Votes
```

**Key relationships:**
- One election can have many candidates
- One candidate can have many votes
- One voter can have many votes (across different elections)
- One vote connects exactly: voter + candidate + election

## For More Info

- **Quick start**: See `QUICKSTART.md`
- **Learning goals & rubric**: See `LEARNING_GOALS.md`
- **Database queries**: See `DATABASE_REFERENCE.md`
- **Source code**: Read the `.py` files (they have detailed comments!)

## What You Can Explain in an Interview

"I built a voting system CLI using Python, SQLAlchemy ORM, and Click. The app manages elections, candidates, and voters through a clean CLI interface. The database has 4 interconnected tables using foreign keys and relationships. I used SQLAlchemy's ORM to avoid writing raw SQL. The code is organized as a proper Python package, uses a virtual environment, and includes beginner-friendly documentation with clear examples."

Stuck? Check the other files for more details!
