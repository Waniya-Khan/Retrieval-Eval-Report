# Retrieval Evaluation Report

## 1. Introduction

This project evaluates retrieval methods for an Agentic AI knowledge base containing 12 Markdown documents. Three approaches are compared: vector search, hybrid search, and hybrid search with reranking.

## 2. Golden Dataset

The evaluation dataset contains 20 questions:
- 16 answerable questions with expected chunk IDs.
- 4 refusal questions with no expected chunks.

The refusal questions are excluded from Recall@5 calculations.

## 3. Evaluation Metric

Recall@5 measures the proportion of expected relevant chunks found in the top five retrieved chunks.

**Formula:**

Recall@5 = Relevant expected chunks retrieved in top 5 / Total expected relevant chunks

## 4. Retrieval Methods

### Vector Search
Uses embeddings and similarity scores to retrieve relevant document chunks.

### Hybrid Search
Combines vector search with BM25 keyword retrieval using Reciprocal Rank Fusion (RRF).

### Reranking
Uses a cross-encoder model to score candidate chunks against the question and reorder them by relevance.

## 5. Document-Level Results

| Method | Recall@5 |
|---|---:|
| Vector Search | 93.75% |
| Hybrid Search | 93.75% |
| Reranking | 93.75% |

## 6. Chunk-Level Results

| Method | Questions | Recall@5 |
|---|---:|---:|
| Vector Search | 16 | 81.25% |
| Hybrid Search | 16 | 78.12% |
| Reranking | 16 | 90.62% |

## 7. Analysis

- Vector search achieved 81.25%.
- Hybrid search achieved 78.12%, slightly below vector search.
- Reranking achieved 90.62%, the highest score.
- Reranking improved chunk-level Recall@5 by approximately 9.37 percentage points compared with vector search.
- Q07 was successfully retrieved by reranking but missed by vector and hybrid search.
- Q08 was missed by all three methods because none retrieved the exact expected LangGraph chunk.
- Q14 was retrieved by vector search and reranking but missed by hybrid search.

The results show that reranking improved exact chunk retrieval in this experiment.

## 8. Limitations

- The dataset contains only 20 questions.
- Recall@5 measures retrieval performance, not final answer quality.
- Results depend on the knowledge base, expected chunk IDs, embedding model, and retrieval configuration.
- Hybrid search did not improve the score in this experiment.

## 9. Conclusion

All three approaches achieved 93.75% document-level Recall@5. At chunk level, reranking achieved the best result at 90.62%, compared with 81.25% for vector search and 78.12% for hybrid search.

Therefore, hybrid retrieval followed by cross-encoder reranking performed best in this experiment.

## 10. Reproduction Commands

Run from the project root:

```powershell
uv sync
uv run python -m evaluation.evaluate
uv run python -m evaluation.evaluate_hybrid
uv run python -m evaluation.evaluate_reranker
uv run python -m evaluation.evaluate_chunk_level
```

## 11. Generated Files

- `reports/v0_results.csv` – Vector document-level results.
- `reports/v1_results.csv` – Hybrid document-level results.
- `reports/v2_results.csv` – Reranking document-level results.
- `reports/vector_chunk_results.csv` – Vector chunk-level results.
- `reports/hybrid_chunk_results.csv` – Hybrid chunk-level results.
- `reports/reranker_chunk_results.csv` – Reranking chunk-level results.
- `reports/chunk_recall_comparison.csv` – Final chunk-level comparison.