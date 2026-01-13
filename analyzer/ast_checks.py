import ast
from typing import List, Dict, Any


class CodeAnalyzer(ast.NodeVisitor):
    def __init__(self, code: str):
        self.code = code
        self.issues: List[Dict[str, Any]] = []
        self.lines = code.splitlines()
        self.functions = []
        self.variables = set()
        self.used_variables = set()

    def analyze(self) -> List[Dict[str, Any]]:
        try:
            tree = ast.parse(self.code)
            self.visit(tree)
            self._check_unused_variables()
            return self.issues
        except SyntaxError as e:
            self.issues.append({
                "type": "Syntax Error",
                "severity": "high",
                "line": e.lineno or 1,
                "message": f"Syntax error: {e.msg}"
            })
            return self.issues

    def visit_FunctionDef(self, node):
        self.functions.append(node)
        # Check function length
        if len(self.lines[node.lineno-1:node.end_lineno]) > 50:
            self.issues.append({
                "type": "Long Function",
                "severity": "medium",
                "line": node.lineno,
                "message": f"Function '{node.name}' is too long ({node.end_lineno - node.lineno + 1} lines)"
            })
        # Check parameter count
        if len(node.args.args) > 5:
            self.issues.append({
                "type": "Too Many Parameters",
                "severity": "medium",
                "line": node.lineno,
                "message": f"Function '{node.name}' has too many parameters ({len(node.args.args)})"
            })
        self.generic_visit(node)

    def visit_For(self, node):
        # Check for nested loops
        nested_count = sum(1 for child in ast.walk(node) if isinstance(child, (ast.For, ast.While)))
        if nested_count > 2:
            self.issues.append({
                "type": "Nested Loop",
                "severity": "high",
                "line": node.lineno,
                "message": "Deeply nested loops detected"
            })
        self.generic_visit(node)

    def visit_While(self, node):
        # Check for nested loops
        nested_count = sum(1 for child in ast.walk(node) if isinstance(child, (ast.For, ast.While)))
        if nested_count > 2:
            self.issues.append({
                "type": "Nested Loop",
                "severity": "high",
                "line": node.lineno,
                "message": "Deeply nested loops detected"
            })
        self.generic_visit(node)

    def visit_Name(self, node):
        if isinstance(node.ctx, ast.Store):
            self.variables.add(node.id)
        elif isinstance(node.ctx, ast.Load):
            self.used_variables.add(node.id)
        self.generic_visit(node)

    def _check_unused_variables(self):
        unused = self.variables - self.used_variables
        for var in unused:
            # Find line where variable is defined
            for i, line in enumerate(self.lines, 1):
                if f'{var} =' in line or f'{var}:' in line:
                    self.issues.append({
                        "type": "Unused Variable",
                        "severity": "low",
                        "line": i,
                        "message": f"Variable '{var}' is defined but never used"
                    })
                    break


def analyze_code(code: str) -> List[Dict[str, Any]]:
    analyzer = CodeAnalyzer(code)
    return analyzer.analyze()
