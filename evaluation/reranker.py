
from fastembed.rerank.cross_encoder import TextCrossEncoder

from evaluation.hybrid_retriever import retrieve_hybrid


# Cross-encoder model
MODEL_NAME = "Xenova/ms-marco-MiniLM-L-6-v2"

# Number of candidates for reranking
CANDIDATE_K = 20

# Number of final results
FINAL_K = 5

# Keep one model instance for reuse
reranker = None


def load_reranker():
    """Load the cross-encoder model only once."""

    global reranker

    if reranker is None:
        print("Loading cross-encoder model...")
        reranker = TextCrossEncoder(model_name=MODEL_NAME)

    return reranker


def rerank_hybrid(question):
    """Retrieve candidates and rerank them using a cross-encoder."""

    # First retrieve 20 candidates using hybrid search
    candidates = retrieve_hybrid(
        question,
        top_k=CANDIDATE_K
    )

    # Load the cross-encoder
    model = load_reranker()

    # Extract candidate text
    documents = [
        chunk["text"] for chunk in candidates
    ]

    # Calculate relevance scores
    scores = list(
        model.rerank(question, documents)
    )

    # Attach reranking scores
    for index, chunk in enumerate(candidates):
        chunk["rerank_score"] = scores[index]

    # Sort by cross-encoder relevance
    reranked_results = sorted(
        candidates,
        key=lambda item: item["rerank_score"],
        reverse=True
    )

    return reranked_results[:FINAL_K]
