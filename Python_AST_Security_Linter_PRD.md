# Product Requirements Document (PRD)

**Project Title:** Python AST Security Linter
**Category:** Python - AI Security & Privacy Tools
**Target Audience:** Python Developers, SecOps.

## 1. Executive Summary & Objective
The Python AST Security Linter uses Python's built-in `ast` module to statically analyze Python scripts for insecure patterns (e.g., using `eval()`, `exec()`, or `subprocess.call` with `shell=True`). Once a dangerous syntax tree is identified, an LLM provides a safer, equivalent refactoring suggestion to prevent sandbox escapes and command injection.

## 2. Core Features & Capabilities
- **Static Analysis:** Parses Python code into an Abstract Syntax Tree (AST).
- **Rule Engine:** Detects dangerous function calls (`eval`, `exec`, `os.system`).
- **AI Refactoring:** Sends the vulnerable code snippet to OpenAI to generate a secure alternative (e.g., using `ast.literal_eval` or `subprocess.run` with list arguments).
- **Reporting:** JSON structured output of findings and remediations.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`, `ast`, `json`

### 3.1 Required Directory Structure
```text
Python_AST_Security_Linter/
├── Python_AST_Security_Linter_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── ast_linter.py
└── tests/
    └── test_ast_linter.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Secure coding practices.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for Python AST linter`.
  - **Commit 2:** Message: `Add AST node visitor for dangerous functions`.
  - **Commit 3:** Message: `Integrate LLM code refactoring suggestions`.

## 5. Security & Edge Cases
- **Scope Limitations:** Static analysis cannot catch all dynamic executions. The AI is used to provide educational remediation, not auto-committing fixes without review.
