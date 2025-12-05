# Quick Start Guide

# TL;DR (copy and paste all of this)

Open your terminal and run these commands **from the project folder**:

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

## If you exit the terminal and come back later

Just run this to re-activate:

```bash
cd /home/james-isaiah/Development/code/se-prep/phase-3/Phase-3-Project-Final
. .venv/bin/activate
```

Then you can run any commands again.

## Key commands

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

## Start fresh (delete all data)

```bash
rm voting.db
python -m src.voting_system init
```

## Get help for a command

```bash
python -m src.voting_system init --help
python -m src.voting_system create-election --help
```

## What's in the project?

- **`src/voting_system/cli.py`** — the commands (read the file to see what each one does)
- **`src/voting_system/models.py`** — the tables: Election, Candidate, Voter, Vote
- **`src/voting_system/db.py`** — how we connect to the database
- **`voting.db`** — the actual data file (created when you run `init`)
- **`.venv/`** — where Python packages live (hidden by default, safe to ignore)

---

**Stuck?** Check the main `README.md` for more details!
