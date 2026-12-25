
from pathlib import Path


def load_documents():
    """
    Load all Markdown documents from the docs folder.
    """

    # Find the main project folder
    project_folder = Path(__file__).resolve().parent.parent

    # Locate the docs folder
    docs_folder = project_folder / "docs"

    documents = []

    # Find all Markdown files
    for file_path in sorted(docs_folder.glob("*.md")):

        # Read the document content
        text = file_path.read_text(encoding="utf-8").strip()

        # Skip empty documents
        if not text:
            continue

        # Store filename and document content
        documents.append({
            "source": file_path.name,
            "text": text
        })

    return documents
