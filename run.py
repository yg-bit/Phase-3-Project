#!/usr/bin/env python3
import os
import sys
import subprocess

os.chdir(os.path.dirname(os.path.abspath(__file__)))

if not os.path.exists('.venv'):
    subprocess.run([sys.executable, '-m', 'venv', '.venv'])

venv_python = '.venv/bin/python' if os.name != 'nt' else '.venv\\Scripts\\python.exe'
subprocess.run([venv_python, '-m', 'pip', 'install', '-q', 'sqlalchemy', 'click', 'tabulate'])

if not os.path.exists('voting.db'):
    subprocess.run([venv_python, '-m', 'src.voting_system', 'init'])

print("Launch Options:")
print("1) Interactive Menu")
print("2) CLI Commands")
choice = input("Choose (1 or 2): ").strip()

if choice == '1':
    subprocess.run([venv_python, '-m', 'src.voting_system', 'menu'])
else:
    subprocess.run([venv_python, '-m', 'src.voting_system', '--help'])
    print("\nRun: python run.py and choose option, or use:")
    print(f"{venv_python} -m src.voting_system <command>")
