# Python AST Security Linter

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
The Python AST Security Linter statically analyzes Python code to identify insecure practices that could lead to sandbox escapes or command injection (e.g., the use of `eval()`, `exec()`, or `os.system()`). When an insecure pattern is detected, the linter leverages OpenAI to suggest a secure refactoring alternative (like using `ast.literal_eval()`).

## Features
- **Static Analysis:** Uses Python's built-in `ast` module to safely analyze code structure without executing it.
- **Rule Engine:** Detects common dangerous functions.
- **AI Remediation:** Provides context-aware secure coding suggestions for each finding.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the linter against a Python script:
```bash
python src/ast_linter.py --file script.py
```
