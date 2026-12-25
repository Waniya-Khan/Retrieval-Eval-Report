import json
from pathlib import Path

# Locate the stored chunks
data_path = Path("data/embeddings.json")

# Load all chunks
chunks = json.loads(data_path.read_text(encoding="utf-8"))

# Documents relevant to Q08
target_sources = [
    "11_langgraph.md",
    "12_agent_workflows.md"
]

# Display complete matching chunks
for chunk in chunks:
    if chunk["source"] in target_sources:
        print("\n" + "=" * 80)
        print("Chunk ID:", chunk["chunk_id"])
        print("Source:", chunk["source"])
        print("-" * 80)
        print(chunk["text"])