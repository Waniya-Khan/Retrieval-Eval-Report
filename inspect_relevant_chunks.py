import json
from pathlib import Path

data = json.loads(
    Path("data/embeddings.json").read_text(encoding="utf-8")
)

targets = [
    "11_langgraph.md::chunk-003",
    "12_agent_workflows.md::chunk-004",
    "05_multi_agent_systems.md::chunk-002",
]

for chunk in data:
    if chunk["chunk_id"] in targets:
        print("\n" + "=" * 65)
        print(chunk["chunk_id"])
        print(chunk["text"])
