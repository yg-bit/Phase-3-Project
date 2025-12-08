
import sys
from src.voting_system.cli import cli
if __name__ == '__main__':
    if len(sys.argv) == 1:
        sys.argv.append('interactive')
    cli()
