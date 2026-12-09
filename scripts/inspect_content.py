"""Quick structural inspection of src/content.py during development."""

from __future__ import annotations

import ast
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src" / "content.py"


def main() -> None:
    tree = ast.parse(SOURCE.read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            print(f"{node.lineno:5} {type(node).__name__:12} {node.name}")
        elif isinstance(node, ast.Assign):
            names = ", ".join(
                target.id for target in node.targets if isinstance(target, ast.Name)
            )
            if names:
                print(f"{node.lineno:5} assign       {names}")
        elif isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
            func = node.value.func
            if isinstance(func, ast.Attribute):
                print(f"{node.lineno:5} call         {func.attr}")


if __name__ == "__main__":
    main()
