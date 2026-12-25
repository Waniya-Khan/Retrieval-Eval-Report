
import json
import math
from pathlib import Path

from rag.embeddings import generate_embeddings


def cosine_similarity(vector_a, vector_b):
    """Calculate cosine similarity between two vectors."""

    dot_product = sum(
        a * b for a, b in zip(vector_a, vector_b)
    )

    magnitude_a = math.sqrt(sum(a * a for a in vector_a))
    magnitude_b = math.sqrt(sum(b * b for b in vector_b))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)


def retrieve_documents(question, top_k=5):
    """Retrieve relevant chunks and adjacent chunks from the best source."""

    project_folder = Path(__file__).resolve().parent.parent
    data_file = project_folder / "data" / "embeddings.json"

    with open(data_file, "r", encoding="utf-8") as file:
        saved_data = json.load(file)

    question_embedding = generate_embeddings([question])[0]

    results = []

    for item in saved_data:
        score = cosine_similarity(
            question_embedding,
            item["embedding"]
        )

        results.append({
            "chunk_id": item["chunk_id"],
            "source": item["source"],
            "text": item["text"],
            "score": score
        })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    # Keep the original top-ranked results
    selected = results[:top_k]

    if not selected:
        return []

        # Find the most relevant source document and chunk
    best_result = selected[0]
    best_source = best_result["source"]

    selected_ids = {
        item["chunk_id"] for item in selected
    }

    best_chunk_number = int(
        best_result["chunk_id"].split("chunk-")[-1]
    )

    # Add the next three chunks from the best-matching document
    for offset in range(1, 4):

        next_chunk_number = best_chunk_number + offset

        next_chunk_id = (
            f"{best_source}::chunk-{next_chunk_number:03d}"
        )

        if next_chunk_id in selected_ids:
            continue

        for candidate in saved_data:

            if candidate["chunk_id"] == next_chunk_id:

                score = cosine_similarity(
                    question_embedding,
                    candidate["embedding"]
                )

                selected.append({
                    "chunk_id": candidate["chunk_id"],
                    "source": candidate["source"],
                    "text": candidate["text"],
                    "score": score
                })

                selected_ids.add(next_chunk_id)
                break

    return selected