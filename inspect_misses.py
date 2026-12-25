import csv
from pathlib import Path

for filename in [
    "reports/vector_chunk_results.csv",
    "reports/hybrid_chunk_results.csv",
    "reports/reranker_chunk_results.csv",
]:
    print("\n" + "=" * 65)
    print(filename)

    with open(filename, encoding="utf-8") as file:
        for row in csv.DictReader(file):
            if row["question_id"] in ["Q07", "Q08", "Q14"]:
                print("\n", row["question_id"], "Recall:", row["recall_at_5"])
                print("Expected:", row["expected_chunks"])
                print("Retrieved:", row["retrieved_chunks"])
