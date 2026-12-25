import ast
from pathlib import Path

files = [
    "rag/retriever.py",
    "evaluation/evaluate.py",
    "evaluation/hybrid_retriever.py",
    "evaluation/evaluate_hybrid.py",
    "evaluation/reranker.py",
    "evaluation/evaluate_reranker.py",
]

for name in files:
    print("\n" + "=" * 60)
    print(name)

    path = Path(name)
    if not path.exists():
        print("FILE NOT FOUND")
        continue

    tree = ast.parse(path.read_text(encoding="utf-8"))

    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            args = ", ".join(arg.arg for arg in node.args.args)
            print(f"FUNCTION: {node.name}({args})")
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            print("IMPORT:", ast.unparse(node))
