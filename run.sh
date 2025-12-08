#!/bin/bash
cd "$(dirname "$0")"
[ ! -d .venv ] && python3 -m venv .venv
. .venv/bin/activate
pip install -q sqlalchemy click tabulate
[ ! -f voting.db ] && python -m src.voting_system init

echo "Launch Options:"
echo "1) Interactive Menu"
echo "2) CLI Commands"
read -p "Choose (1 or 2): " choice

if [ "$choice" = "1" ]; then
    python -m src.voting_system menu
else
    echo "
Available commands:"
    python -m src.voting_system --help
    echo "
Run: python -m src.voting_system <command>"
fi
