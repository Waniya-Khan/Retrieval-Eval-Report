import json
from pathlib import Path

questions_path = Path("evaluation/golden_questions.json")
chunks_path = Path("data/embeddings.json")

questions = json.loads(questions_path.read_text(encoding="utf-8"))
chunks = json.loads(chunks_path.read_text(encoding="utf-8"))

for question in questions:
    print("\n" + "=" * 80)
    print("ID:", question["id"])
    print("Question:", question["question"])
    print("Expected answer:", question["expected_answer"])
    print("Expected sources:", question["expected_sources"])

    for chunk in chunks:
        if chunk["source"] in question["expected_sources"]:
            print("\nChunk ID:", chunk["chunk_id"])
            print("Text:", chunk["text"])