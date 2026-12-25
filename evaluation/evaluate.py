import json
import csv
from pathlib import Path

from rag.retriever import retrieve_documents


# Number of chunks to retrieve
TOP_K = 5

# Find the main project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Dataset and report locations
QUESTIONS_FILE = PROJECT_DIR / "evaluation" / "golden_questions.json"
OUTPUT_FILE = PROJECT_DIR / "reports" / "v0_results.csv"


def load_questions():
    """Load the golden evaluation questions."""

    with open(QUESTIONS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def calculate_recall(expected_sources, retrieved_sources):
    """Calculate the fraction of expected sources retrieved."""

    if not expected_sources:
        return None

    expected = set(expected_sources)
    retrieved = set(retrieved_sources)

    correct = expected.intersection(retrieved)

    return len(correct) / len(expected)


def evaluate_retriever():
    """Evaluate the original vector retriever."""

    questions = load_questions()

    results = []
    recall_scores = []

    print("\n===== V0: VECTOR RETRIEVAL EVALUATION =====\n")

    for item in questions:

        question = item["question"]
        expected_sources = item["expected_sources"]

        # Retrieve the top five chunks
        chunks = retrieve_documents(question, top_k=TOP_K)

        # Keep exactly the top five results
        chunks = chunks[:TOP_K]

        # Extract source document names
        retrieved_sources = [
            chunk["source"] for chunk in chunks
        ]

        # Calculate Recall@5
        recall = calculate_recall(
            expected_sources,
            retrieved_sources
        )

        # Ignore refusal questions in recall average
        if recall is not None:
            recall_scores.append(recall)

        # Prepare result for CSV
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

        print(f'{item["id"]} | Recall@5: {results[-1]["recall_at_5"]}')

    # Save results in CSV format
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()
        writer.writerows(results)

    # Calculate average recall
    if recall_scores:
        average = sum(recall_scores) / len(recall_scores)

        print(f"\nAverage Recall@5: {average:.2%}")

    print(f"\nResults saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    evaluate_retriever()