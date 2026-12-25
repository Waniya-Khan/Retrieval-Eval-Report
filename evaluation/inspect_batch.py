import json
from pathlib import Path

questions = json.loads(Path("evaluation/golden_questions.json").read_text(encoding="utf-8"))
chunks = json.loads(Path("data/embeddings.json").read_text(encoding="utf-8"))

target_ids = ["Q11", "Q12", "Q13", "Q14", "Q15", "Q16"]

for question in questions:
    if question["id"] not in target_ids:
        continue

    print("\n" + "=" * 60)
    print(question["id"], "-", question["question"])
    print("Expected:", question["expected_answer"])

    for chunk in chunks:
        if chunk["source"] in question["expected_sources"]:
            print("\n", chunk["chunk_id"], "-", chunk["text"][:250].replace("\n", " "))