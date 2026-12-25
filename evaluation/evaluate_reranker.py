
import csv
from pathlib import Path

from evaluation.evaluate import (
    load_questions,
    calculate_recall
)

from evaluation.reranker import rerank_hybrid


# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_FILE = PROJECT_DIR / "reports" / "v2_results.csv"


def evaluate_reranker():
    """Evaluate hybrid retrieval with cross-encoder reranking."""

    questions = load_questions()

    results = []
    recall_scores = []

    print("\n===== V2: CROSS-ENCODER RERANKING EVALUATION =====\n")

    for item in questions:

        question = item["question"]
        expected_sources = item["expected_sources"]

        # Retrieve and rerank candidates
        chunks = rerank_hybrid(question)

        retrieved_sources = [
            chunk["source"] for chunk in chunks
        ]

        # Calculate Recall@5
        recall = calculate_recall(
            expected_sources,
            retrieved_sources
        )

        if recall is not None:
            recall_scores.append(recall)

        results.append({
            "id": item["id"],
            "type": item["type"],
            "question": question,
            "expected_sources": ", ".join(expected_sources),
            "retrieved_sources": ", ".join(retrieved_sources),
            "recall_at_5": (
                round(recall, 4) if recall is not None else "N/A"
            )
        })

        score_display = (
            f"{recall:.2f}" if recall is not None else "N/A"
        )

        print(f'{item["id"]} | Recall@5: {score_display}')

    # Save results to CSV
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()
        writer.writerows(results)

    # Calculate average Recall@5
    if recall_scores:

        average = sum(recall_scores) / len(recall_scores)

        print(f"\nAverage Recall@5: {average:.2%}")

    print(f"\nResults saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    evaluate_reranker()
