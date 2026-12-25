# Agentic AI Knowledge Base – Retrieval Evaluation

## Project Overview

This project evaluates retrieval methods for an Agentic AI knowledge base containing 12 Markdown documents.

The project compares:
1. Vector Search
2. Hybrid Search (Vector + BM25)
3. Hybrid Search with Cross-Encoder Reranking

## Evaluation Dataset

The golden dataset contains 20 questions:
- 16 answerable questions with expected relevant chunks.
- 4 refusal questions that test information outside the knowledge base.

## Results

### Document-Level Recall@5

| Method | Recall@5 |
|---|---:|
| Vector Search | 93.75% |
| Hybrid Search | 93.75% |
| Reranking | 93.75% |

### Chunk-Level Recall@5

| Method | Recall@5 |
|---|---:|
| Vector Search | 81.25% |
| Hybrid Search | 78.12% |
| Reranking | 90.62% |

Reranking achieved the highest chunk-level Recall@5.

## Run the Evaluations

Install dependencies:

```powershell
uv sync
```

Run the evaluations:

```powershell
uv run python -m evaluation.evaluate
uv run python -m evaluation.evaluate_hybrid
uv run python -m evaluation.evaluate_reranker
uv run python -m evaluation.evaluate_chunk_level
```

## Project Structure

- `docs/` – 12 knowledge-base documents.
- `rag/` – RAG pipeline implementation.
- `data/` – Stored document embeddings.
- `evaluation/` – Golden questions and evaluation scripts.
- `reports/` – CSV evaluation results and detailed report.

## Technologies

Python, uv, FastEmbed, vector similarity search, BM25, Reciprocal Rank Fusion, cross-encoder reranking, CSV, and Markdown.

## Detailed Report

See `reports/evaluation_report.md` for methodology, results, analysis, and limitations.