
from evaluation.evaluate import load_questions
from rag.retriever import retrieve_documents

TOP_K = 5


def inspect_chunks():
    """Display the top retrieved chunks for each answerable question."""

    questions = load_questions()

    for question in questions:
        if not question["expected_sources"]:
            continue

        print("\n" + "=" * 80)
        print(question["id"], "-", question["question"])
        print("Expected documents:", question["expected_sources"])
        print("-" * 80)

        results = retrieve_documents(
            question["question"],
            top_k=TOP_K
        )

        for chunk in results:
            print("\nChunk ID:", chunk["chunk_id"])
            print("Source:", chunk["source"])
            print("Similarity:", round(chunk["score"], 4))
            print("Text:", chunk["text"][:350].replace("\n", " "))


if __name__ == "__main__":
    inspect_chunks()
