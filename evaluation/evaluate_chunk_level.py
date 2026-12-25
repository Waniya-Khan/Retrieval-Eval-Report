import csv
from pathlib import Path

from evaluation.evaluate import load_questions
from rag.retriever import retrieve_documents
from evaluation.hybrid_retriever import retrieve_hybrid
from evaluation.reranker import rerank_hybrid


TOP_K = 5
REPORTS_DIR = Path("reports")

METHODS = {
    "vector": lambda question: retrieve_documents(question, top_k=TOP_K),
    "hybrid": lambda question: retrieve_hybrid(question, top_k=TOP_K),
    "reranker": lambda question: rerank_hybrid(question),
}


def calculate_chunk_recall(expected_chunks, retrieved_chunks):
    """Calculate the proportion of expected chunks found in the top five."""
    expected = set(expected_chunks)
    retrieved = set(retrieved_chunks)

    if not expected:
        return None

    return len(expected.intersection(retrieved)) / len(expected)


def evaluate_method(method_name, retrieve_function, questions):
    """Evaluate one retrieval method and save its question-level results."""
    rows = []
    recall_scores = []

    for question_data in questions:
        question_id = question_data["id"]
        question = question_data["question"]
        expected_chunks = question_data.get("expected_chunks", [])

        # Refusal questions have no expected chunks, so skip Recall@5.
        if not expected_chunks:
            continue

        results = retrieve_function(question)

        # Keep only the first five retrieved chunks.
        results = results[:TOP_K]

        retrieved_chunks = [
            chunk["chunk_id"] for chunk in results
        ]

        recall = calculate_chunk_recall(
            expected_chunks,
            retrieved_chunks
        )

        recall_scores.append(recall)

        rows.append({
            "question_id": question_id,
            "question": question,
            "expected_chunks": " | ".join(expected_chunks),
            "retrieved_chunks": " | ".join(retrieved_chunks),
            "recall_at_5": round(recall, 4),
        })

        print(
            f"{method_name.upper()} | {question_id} | "
            f"Recall@5: {recall:.2%}"
        )

    output_file = REPORTS_DIR / f"{method_name}_chunk_results.csv"

    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "question_id",
            "question",
            "expected_chunks",
            "retrieved_chunks",
            "recall_at_5",
        ])
        writer.writeheader()
        writer.writerows(rows)

    average_recall = (
        sum(recall_scores) / len(recall_scores)
        if recall_scores else 0
    )

    return {
        "method": method_name,
        "questions_evaluated": len(recall_scores),
        "mean_recall_at_5": round(average_recall, 4),
        "recall_percentage": round(average_recall * 100, 2),
    }


def main():
    REPORTS_DIR.mkdir(exist_ok=True)
    questions = load_questions()

    answerable_count = sum(
        1 for question in questions
        if question.get("expected_chunks")
    )

    print(f"Total questions: {len(questions)}")
    print(f"Answerable questions: {answerable_count}")
    print(f"Top K: {TOP_K}")

    comparison = []

    for method_name, retrieve_function in METHODS.items():
        print(f"\n{'=' * 55}")
        print(f"Evaluating: {method_name.upper()}")
        print("=" * 55)

        result = evaluate_method(
            method_name,
            retrieve_function,
            questions
        )
        comparison.append(result)

    comparison_file = REPORTS_DIR / "chunk_recall_comparison.csv"

    with open(comparison_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "method",
            "questions_evaluated",
            "mean_recall_at_5",
            "recall_percentage",
        ])
        writer.writeheader()
        writer.writerows(comparison)

    print(f"\n{'=' * 55}")
    print("FINAL CHUNK-LEVEL RECALL@5 COMPARISON")
    print("=" * 55)

    for result in comparison:
        print(
            f"{result['method'].upper():10} "
            f"{result['recall_percentage']:.2f}% "
            f"({result['questions_evaluated']} questions)"
        )

    print(f"\nComparison saved: {comparison_file}")


if __name__ == "__main__":
    main()
