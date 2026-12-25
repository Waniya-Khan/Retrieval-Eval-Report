
import json
from pathlib import Path
from fastembed import TextEmbedding


model = TextEmbedding(
    model_name="BAAI/bge-small-en-v1.5"
)


def generate_embeddings(texts):
    """Convert text into numerical vectors."""

    embeddings = list(model.embed(texts))

    return [embedding.tolist() for embedding in embeddings]


def save_embeddings(chunks, embeddings):
    """Save chunks, IDs, sources, and embeddings as JSON."""

    project_folder = Path(__file__).resolve().parent.parent
    data_folder = project_folder / "data"

    data_folder.mkdir(exist_ok=True)

    saved_data = []

    for chunk, embedding in zip(chunks, embeddings):

        saved_data.append({
            "chunk_id": chunk["chunk_id"],
            "source": chunk["source"],
            "text": chunk["text"],
            "embedding": embedding
        })

    output_file = data_folder / "embeddings.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(saved_data, file)

    print("Embeddings saved successfully!")
    print("Total saved:", len(saved_data))
