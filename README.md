# Python Calculator

A command-line calculator built in Python with full unit testing and 100% coverage.

## Features
- REPL interface
- Arithmetic operations: add, subtract, multiply, divide
- History tracking
- Input validation and error handling
- CI/CD via GitHub Actions

## Setup
```bash
git clone <repo-url>
cd python-calculator
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest --cov=app tests/
```
