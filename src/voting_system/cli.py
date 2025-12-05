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


@cli.command(help="Run in interactive mode.")
def interactive():
    click.echo("Voting System")

    while True:
        click.echo("\nOptions:")
        click.echo("1. Create election")
        click.echo("2. Add candidate")
        click.echo("3. Register voter")
        click.echo("4. Cast vote")
        click.echo("5. View results")
        click.echo("6. List elections")
        click.echo("7. List candidates")
        click.echo("8. Help")
        click.echo("9. Exit")

        choice = input("Choice: ").strip()

        if choice == "1":
            name = input("Election name: ").strip()
            if name:
                with get_session() as session:
                    e = Election(name=name)
                    session.add(e)
                    session.commit()
                    click.echo(f"Created election {e.id}")
            else:
                click.echo("Name required")

        elif choice == "2":
            election_id = input("Election ID: ").strip()
            if election_id.isdigit():
                election_id = int(election_id)
                name = input("Candidate name: ").strip()
                if name:
                    with get_session() as session:
                        election = session.get(Election, election_id)
                        if not election:
                            click.echo("Election not found")
                        else:
                            c = Candidate(name=name, election=election)
                            session.add(c)
                            session.commit()
                            click.echo(f"Added candidate {c.id}")
                else:
                    click.echo("Name required")
            else:
                click.echo("Invalid ID")

        elif choice == "3":
            name = input("Name: ").strip()
            email = input("Email: ").strip()
            if name and email:
                with get_session() as session:
                    exists = session.query(Voter).filter_by(email=email).first()
                    if exists:
                        click.echo("Email already registered")
                    else:
                        v = Voter(name=name, email=email)
                        session.add(v)
                        session.commit()
                        click.echo(f"Registered voter {v.id}")
            else:
                click.echo("Name and email required")

        elif choice == "4":
            email = input("Email: ").strip()
            candidate_id = input("Candidate ID: ").strip()
            if email and candidate_id.isdigit():
                candidate_id = int(candidate_id)
                with get_session() as session:
                    voter = session.query(Voter).filter_by(email=email).first()
                    if not voter:
                        click.echo("Voter not found")
                        continue
                    candidate = session.get(Candidate, candidate_id)
                    if not candidate:
                        click.echo("Candidate not found")
                        continue
                    existing = session.query(Vote).filter_by(voter_id=voter.id, election_id=candidate.election_id).first()
                    if existing:
                        click.echo("Already voted in this election")
                    else:
                        vote = Vote(voter_id=voter.id, candidate_id=candidate.id, election_id=candidate.election_id)
                        session.add(vote)
                        session.commit()
                        click.echo("Vote cast")
            else:
                click.echo("Invalid input")

        elif choice == "5":
            election_id = input("Election ID: ").strip()
            if election_id.isdigit():
                election_id = int(election_id)
                with get_session() as session:
                    election = session.get(Election, election_id)
                    if not election:
                        click.echo("Election not found")
                    else:
                        rows = []
                        for c in election.candidates:
                            count = session.query(Vote).filter_by(candidate_id=c.id).count()
                            rows.append((c.id, c.name, count))
                        click.echo(f"Results for {election.name}:")
                        click.echo(tabulate(rows, headers=["ID", "Name", "Votes"]))
            else:
                click.echo("Invalid ID")

        elif choice == "6":
            with get_session() as session:
                rows = []
                for e in session.query(Election).order_by(Election.id).all():
                    rows.append((e.id, e.name, "Yes" if e.is_active else "No"))
                click.echo(tabulate(rows, headers=["ID", "Name", "Active"]))

        elif choice == "7":
            election_id = input("Election ID: ").strip()
            if election_id.isdigit():
                election_id = int(election_id)
                with get_session() as session:
                    election = session.get(Election, election_id)
                    if not election:
                        click.echo("Election not found")
                    else:
                        rows = [(c.id, c.name) for c in election.candidates]
                        click.echo(tabulate(rows, headers=["ID", "Name"]))
            else:
                click.echo("Invalid ID")

        elif choice == "8":
            click.echo("\nHelp:")
            click.echo("1. Create election - Make a new election")
            click.echo("2. Add candidate - Add someone to vote for in an election")
            click.echo("3. Register voter - Sign up to vote with your email")
            click.echo("4. Cast vote - Vote for a candidate")
            click.echo("5. View results - See current vote counts")
            click.echo("6. List elections - Show all elections")
            click.echo("7. List candidates - Show candidates for an election")
            click.echo("8. Help - Show this help message")
            click.echo("9. Exit - Quit the program")

        elif choice == "9":
            break

        else:
            click.echo("Invalid choice")


# Election Management
@cli.command(name="create-election", help="Create a new election by name.")
@click.argument("name")
def create_election(name):
    with get_session() as session:
        e = Election(name=name)
        session.add(e)
        session.commit()
        click.echo(f"Created election #{e.id}: {e.name}")


@cli.command(name="delete-election", help="Delete an election by ID.")
@click.argument("election_id", type=int)
def delete_election(election_id):
    with get_session() as session:
        election = session.get(Election, election_id)
        if not election:
            click.echo("Election not found.")
            return
        session.delete(election)
        session.commit()
        click.echo(f"Deleted election #{election_id}: {election.name}")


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
@cli.command(name="cast-vote", help="Cast a ranked-choice vote: provide voter email and candidate IDs in order (comma-separated, up to 5).")
@click.option("--voter", "voter_email", required=True, help="Voter email")
@click.option("--ranks", required=True, help="Candidate IDs in order (comma-separated, up to 5)")
def cast_vote(voter_email, ranks):
    with get_session() as session:
        voter = session.query(Voter).filter_by(email=voter_email).first()
        if not voter:
            click.echo("Voter not found. Register first with register-voter.")
            return

        # Parse ranks
        rank_list = [int(x.strip()) for x in ranks.split(',') if x.strip()]
        if len(rank_list) > 5:
            click.echo("Maximum 5 ranks allowed.")
            return

        # Check if all candidates exist and are in the same election
        candidates = []
        election_id = None
        for cid in rank_list:
            candidate = session.get(Candidate, cid)
            if not candidate:
                click.echo(f"Candidate {cid} not found. Check candidate ID with list-candidates.")
                return
            if election_id is None:
                election_id = candidate.election_id
            elif election_id != candidate.election_id:
                click.echo("All candidates must be in the same election.")
                return
            candidates.append(candidate)

        # Check if voter already voted in this election
        existing = session.query(Vote).filter_by(voter_id=voter.id, election_id=election_id).first()
        if existing:
            click.echo("Already voted in this election.")
            return

        # Create vote with ranks
        vote_kwargs = {'voter_id': voter.id, 'election_id': election_id}
        for i, cid in enumerate(rank_list, 1):
            vote_kwargs[f'rank_{i}_candidate_id'] = cid

        vote = Vote(**vote_kwargs)
        session.add(vote)
        session.commit()
        click.echo("Ranked-choice vote recorded.")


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
