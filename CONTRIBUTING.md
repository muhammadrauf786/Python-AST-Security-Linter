# Contributing

Thanks for your interest in the Python AST Security Linter.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for rule or verdict changes.
- Import, scope, and alias resolution come before new names.
- Synthetic files only.
- Add tests with shadowed, aliased, dynamic, and deserialization shapes.
