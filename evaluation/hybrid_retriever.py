
import json
import re
import math
from collections import Counter
from pathlib import Path

from rag.embeddings import generate_embeddings
from rag.retriever import cosine_similarity


# Number of final chunks to return
TOP_K = 5

# RRF ranking constant
RRF_K = 60

# Find the main project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Existing Assignment 5 embeddings
DATA_FILE = PROJECT_DIR / "data" / "embeddings.json"


def load_chunks():
    """Load the existing chunks and their embeddings."""

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def tokenize(text):
    """Convert text into lowercase words."""

    return re.findall(r"\b\w+\b", text.lower())


def calculate_bm25(query, documents, k1=1.5, b=0.75):
    """Calculate BM25 scores for all chunks."""

    query_words = tokenize(query)

    document_words = [
        tokenize(document["text"])
        for document in documents
    ]

    document_lengths = [
        len(words) for words in document_words
    ]

    average_length = (
        sum(document_lengths) / len(document_lengths)
        if document_lengths else 0
    )

    total_documents = len(documents)
    document_frequency = Counter()

    for words in document_words:
        document_frequency.update(set(words))

    scores = []

    for index, words in enumerate(document_words):

        word_counts = Counter(words)
        document_length = document_lengths[index]
        score = 0.0

        for word in query_words:

            frequency = word_counts[word]

            if frequency == 0:
                continue

            doc_frequency = document_frequency[word]

            inverse_frequency = math.log(
                1 + (
                    total_documents - doc_frequency + 0.5
                ) / (doc_frequency + 0.5)
            )

            length_factor = (
                frequency + k1 * (
                    1 - b + b * document_length / average_length
                )
            )

            term_score = (
                inverse_frequency
                * frequency * (k1 + 1)
                / length_factor
            )

            score += term_score

        scores.append(score)

    return scores



def reciprocal_rank_fusion(vector_results, bm25_results, top_k=TOP_K):
    """Combine vector and BM25 rankings using RRF."""

    combined_scores = {}

    rankings = [vector_results, bm25_results]

    for ranking in rankings:

        for position, item in enumerate(ranking, start=1):

            chunk_id = item["chunk_id"]

            if chunk_id not in combined_scores:
                combined_scores[chunk_id] = {
                    **item,
                    "score": 0.0
                }

            combined_scores[chunk_id]["score"] += (
                1 / (RRF_K + position)
            )

    # Sort chunks by their combined RRF scores
    final_results = sorted(
        combined_scores.values(),
        key=lambda item: item["score"],
        reverse=True
    )

    # Return the requested number of results
    return final_results[:top_k]

def retrieve_hybrid(question, top_k=TOP_K):
    """Retrieve relevant chunks using vector and BM25 search."""

    chunks = load_chunks()

    # Vector search
    question_embedding = generate_embeddings([question])[0]

    vector_results = []

    for chunk in chunks:

        score = cosine_similarity(
            question_embedding,
            chunk["embedding"]
        )

        vector_results.append({
            "chunk_id": chunk["chunk_id"],
            "source": chunk["source"],
            "text": chunk["text"],
            "score": score
        })

    vector_results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    vector_results = vector_results[:top_k]

    # BM25 search
    bm25_scores = calculate_bm25(question, chunks)

    bm25_results = []

    for index, score in enumerate(bm25_scores):

        bm25_results.append({
            "chunk_id": chunks[index]["chunk_id"],
            "source": chunks[index]["source"],
            "text": chunks[index]["text"],
            "score": score
        })

    bm25_results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    bm25_results = bm25_results[:top_k]

    # Combine both rankings
    return reciprocal_rank_fusion(
    vector_results,
    bm25_results,
    top_k=top_k
)
