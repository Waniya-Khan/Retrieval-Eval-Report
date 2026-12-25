import ast
from pathlib import Path

targets = {
    "rag/retriever.py": ["retrieve_documents"],
    "evaluation/hybrid_retriever.py": ["retrieve_hybrid"],
    "evaluation/reranker.py": ["rerank_hybrid"],
}

for filename, names in targets.items():
    tree = ast.parse(Path(filename).read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in names:
            print("\n" + "=" * 65)
            print(f"{filename} - {node.name}")
            print(ast.unparse(node))
