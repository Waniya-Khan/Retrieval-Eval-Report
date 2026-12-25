
def create_chunks(documents, chunk_size=800, overlap=150):
    """
    Divide documents into overlapping character-based chunks.
    """

    chunks = []

    for document in documents:

        text = document["text"]
        start = 0
        chunk_number = 1

        while start < len(text):

            end = start + chunk_size
            chunk_text = text[start:end].strip()

            if chunk_text:
                chunks.append({
                    "source": document["source"],
                    "chunk_id": (
                        f"{document['source']}::chunk-{chunk_number:03d}"
                    ),
                    "text": chunk_text
                })

                chunk_number += 1

            # Move forward while retaining overlapping characters
            start += chunk_size - overlap

    return chunks
