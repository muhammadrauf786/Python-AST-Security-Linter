import argparse
import ast
import json
import os
import sys

try:
    import openai
except ImportError:
    openai = None

DANGEROUS_FUNCTIONS = {'eval', 'exec', 'system'}

class SecurityNodeVisitor(ast.NodeVisitor):
    def __init__(self):
        self.findings = []

    def visit_Call(self, node):
        func_name = None
        if isinstance(node.func, ast.Name):
            func_name = node.func.id
        elif isinstance(node.func, ast.Attribute):
            func_name = node.func.attr

        if func_name in DANGEROUS_FUNCTIONS:
            self.findings.append({
                "line": node.lineno,
                "function": func_name,
                "issue": f"Use of potentially dangerous function '{func_name}' detected."
            })
            
        # Specific check for subprocess.call with shell=True
        if func_name in ('call', 'Popen', 'run'):
            for keyword in node.keywords:
                if keyword.arg == 'shell' and isinstance(keyword.value, ast.Constant) and keyword.value.value is True:
                    self.findings.append({
                        "line": node.lineno,
                        "function": f"subprocess.{func_name}",
                        "issue": f"subprocess call with shell=True detected. This can lead to command injection."
                    })
                    
        self.generic_visit(node)

def analyze_file(filepath: str) -> list:
    try:
        with open(filepath, 'r') as f:
            content = f.read()
        tree = ast.parse(content)
        visitor = SecurityNodeVisitor()
        visitor.visit(tree)
        return visitor.findings, content
    except SyntaxError as e:
        return [{"error": f"Syntax error in file: {e}"}], ""
    except Exception as e:
        return [{"error": str(e)}], ""

def ai_refactor_suggestion(finding: dict, file_content: str) -> str:
    if not openai:
        return "OpenAI not installed. Suggestion skipped."
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "OPENAI_API_KEY not set. Suggestion skipped."

    openai.api_key = api_key
    
    # Extract the specific line
    lines = file_content.splitlines()
    line_content = lines[finding['line'] - 1] if 0 < finding['line'] <= len(lines) else ""
    
    prompt = f"""You are a Python security expert. 
A static analysis tool flagged a potential security vulnerability in a script.
Issue: {finding['issue']}
Line {finding['line']}: {line_content}

Provide a secure, exact refactoring suggestion to replace this line (e.g. using ast.literal_eval instead of eval, or passing a list instead of shell=True). Keep the explanation to 1 sentence, and provide the code snippet.
"""
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a secure coding assistant."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=150
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"AI Error: {str(e)}"

def main():
    parser = argparse.ArgumentParser(description="Python AST Security Linter")
    parser.add_argument("--file", type=str, required=True, help="Path to Python file to lint")
    args = parser.parse_args()

    if not os.path.exists(args.file):
        print(f"Error: {args.file} not found.")
        sys.exit(1)

    print(f"[*] Parsing AST for {args.file}...\n")
    findings, content = analyze_file(args.file)
    
    if not findings:
        print("[+] No insecure AST patterns detected.")
        sys.exit(0)
        
    if "error" in findings[0]:
        print(f"[!] {findings[0]['error']}")
        sys.exit(1)
        
    print(f"[!] Found {len(findings)} insecure patterns. Generating AI remediations...")
    
    for f in findings:
        f['ai_suggestion'] = ai_refactor_suggestion(f, content)

    print("\n--- AST Linter Report ---")
    print(json.dumps(findings, indent=2))

if __name__ == "__main__":
    main()
