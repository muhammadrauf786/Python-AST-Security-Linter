# Python AST Security Linter: Name Matching Sketch

A small Python checker that walks call nodes in an abstract syntax tree, flags calls spelled eval, exec, or system, flags call, Popen, or run with a literal shell=True, and asks a model for a safer replacement line.

Full write-up: https://muhammadrauf.com/python-ast-security-linter-name-matching/

## Honest scope, read first

Verified on 2026-12-27: identity is never resolved. A local function shadowing eval is flagged, your own class method named system is flagged, and any object with a run method and shell=True is reported as subprocess.run. One alias defeats the rule: assigning eval to another name, fetching it with getattr, or compiling a string all pass clean. subprocess check_output with shell=True, getoutput, os popen, execv, and spawnl are not named. A variable, truthy integer, or unpacked shell flag passes; only literal True matches. pickle, marshal, and unsafe yaml loading are absent. Findings and clean results both exit zero, so a pipeline cannot gate on findings. The exact flagged line is sent to a model verbatim with no redaction. Live model behaviour was not verified; fake replies forced empty choices and empty content. Use synthetic files only.

## Features

- AST call visitor over a single Python file
- Dangerous name list: eval, exec, system
- Literal shell=True check for call, Popen, and run method names
- AI replacement suggestion per finding when a key is set
- One unit test for the happy path spellings

## Installation

```bash
git clone https://github.com/muhammadrauf786/Python-AST-Security-Linter.git
cd Python-AST-Security-Linter
pip install -r requirements.txt
python src/ast_linter.py --file script.py
```

Use synthetic files only. Set OPENAI_API_KEY only if you accept the prompt behaviour above. Python 3.9 or newer.

## Testing

```bash
python -m unittest discover -s tests -v
```

One test passes. Probes on 2026-12-27 verified shadowed eval flagged, alias and getattr clean, compile clean, check_output shell clean, variable shell clean, pickle clean, findings exiting zero, and planted line text reaching the model prompt verbatim.

## Limitations

- Name matching instead of import, scope, and alias resolution
- Three dangerous names and three subprocess names only
- No deserialization, secrets, weak hash, or verification checks
- No rule identifiers, severity, confidence, column, or suppression
- Banner lines before JSON output, findings exit zero

## Contributing

See CONTRIBUTING.md. Identity resolution and a wider catalog come before new names.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
