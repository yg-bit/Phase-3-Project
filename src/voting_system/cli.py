import click
from tabulate import tabulate

from .db import get_session, init_db
from .models import Election, Candidate, Voter, Vote


# Database Setup
@click.group()
def cli():
    """Simple Voting App CLI.

    Run `python -m src.voting_system COMMAND` from the project root.
    """
    pass


@cli.command(help="Create the database file and tables. Run this first.")
def init():
    init_db()
    click.echo("Database created: voting.db (delete this file to reset).")


# Election Management
@cli.command(name="create-election", help="Create a new election by name.")
@click.argument("name")
def create_election(name):
    with get_session() as session:
        e = Election(name=name)
        session.add(e)
        session.commit()
        click.echo(f"Created election #{e.id}: {e.name}")


@cli.command(name="add-candidate", help="Add a candidate to an election.")
@click.argument("election_id", type=int)
@click.argument("name")
def add_candidate(election_id, name):
    with get_session() as session:
        election = session.get(Election, election_id)
        if not election:
            click.echo("Election not found. Check election ID with list-elections.")
            return
        c = Candidate(name=name, election=election)
        session.add(c)
        session.commit()
        click.echo(f"Added candidate #{c.id} ({c.name}) to election #{election.id}.")


@cli.command(name="list-elections", help="List all elections.")
def list_elections():
    with get_session() as session:
        rows = []
        for e in session.query(Election).order_by(Election.id).all():
            rows.append((e.id, e.name, bool(e.is_active)))
        click.echo(tabulate(rows, headers=["ID", "Name", "Active"]))


@cli.command(name="list-candidates", help="List candidates for an election.")
@click.argument("election_id", type=int)
def list_candidates(election_id):
    with get_session() as session:
        election = session.get(Election, election_id)
        if not election:
            click.echo("Election not found.")
            return
        rows = [(c.id, c.name) for c in election.candidates]
        click.echo(tabulate(rows, headers=["ID", "Name"]))


# Voter Management
@cli.command(name="register-voter", help="Register a voter with name and email.")
@click.argument("name")
@click.argument("email")
def register_voter(name, email):
    with get_session() as session:
        exists = session.query(Voter).filter_by(email=email).first()
        if exists:
            click.echo("Email already registered.")
            return
        v = Voter(name=name, email=email)
        session.add(v)
        session.commit()
        click.echo(f"Registered voter #{v.id}: {v.name} <{v.email}>")


# Voting
@cli.command(name="cast-vote", help="Cast a vote: provide voter email and candidate ID.")
@click.option("--voter", "voter_email", required=True, help="Voter email")
@click.option("--candidate-id", "candidate_id", type=int, required=True, help="Candidate ID")
def cast_vote(voter_email, candidate_id):
    with get_session() as session:
        voter = session.query(Voter).filter_by(email=voter_email).first()
        if not voter:
            click.echo("Voter not found. Register first with register-voter.")
            return
        candidate = session.get(Candidate, candidate_id)
        if not candidate:
            click.echo("Candidate not found. Check candidate ID with list-candidates.")
            return
        existing = session.query(Vote).filter_by(voter_id=voter.id, election_id=candidate.election_id).first()
        if existing:
            click.echo("Already voted in this election.")
            return
        vote = Vote(voter_id=voter.id, candidate_id=candidate.id, election_id=candidate.election_id)
        session.add(vote)
        session.commit()
        click.echo("Vote recorded.")


# Results
@cli.command(help="Show results for an election.")
@click.argument("election_id", type=int)
def results(election_id):
    with get_session() as session:
        election = session.get(Election, election_id)
        if not election:
            click.echo("Election not found.")
            return
        rows = []
        for c in election.candidates:
            count = session.query(Vote).filter_by(candidate_id=c.id).count()
            rows.append((c.id, c.name, count))
        click.echo(f"Results for election #{election.id}: {election.name}")
        click.echo(tabulate(rows, headers=["Candidate ID", "Name", "Votes"]))
