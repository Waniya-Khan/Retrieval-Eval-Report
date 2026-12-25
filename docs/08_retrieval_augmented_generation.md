
# Retrieval-Augmented Generation (RAG)

## 1. Introduction

Retrieval-Augmented Generation (RAG) is an approach that combines information retrieval with language model generation.

Instead of relying only on information learned during model training, a RAG system retrieves relevant information from an external knowledge source and provides it to a language model as context.

This helps language models answer questions using specific documents or updated information.

## 2. Why RAG Is Important

Language models may produce incorrect information, lack access to private documents, or have outdated knowledge.

RAG addresses these limitations by retrieving relevant information before generating an answer.

Common applications include:

- Document question-answering systems.
- Customer support knowledge bases.
- Internal company assistants.
- Research assistants.
- Technical documentation search.
- Educational information systems.

## 3. Main Components of a RAG System

### 3.1 Document Collection

The system begins with a collection of knowledge sources, such as PDF files, Markdown documents, text files, or web pages.

### 3.2 Document Loading

Document loading extracts text from the selected sources and prepares it for processing.

### 3.3 Text Chunking

Long documents are divided into smaller pieces called chunks.

Chunking makes retrieval more focused because the system can identify specific sections rather than supplying entire documents.

### 3.4 Embedding Generation

An embedding model converts text into numerical vectors.

These vectors represent semantic information and allow the system to compare the meaning of different text passages.

### 3.5 Vector Storage

The generated embeddings and their associated text and metadata are stored for later retrieval.

A system can use a vector database or a simple local file-based index.

### 3.6 Similarity Search

When a user asks a question, the system generates an embedding for the query and compares it with stored document embeddings.

Cosine similarity is one common method for measuring the similarity between vectors.

### 3.7 Retrieval

The system selects the most relevant document chunks based on their similarity scores.

### 3.8 Answer Generation

The retrieved chunks are provided to a language model along with the user's question.

The model uses this information to prepare a response.

## 4. RAG Pipeline

A basic RAG system follows two major processes.

### 4.1 Indexing Process

1. Collect documents.
2. Load document text.
3. Divide documents into overlapping chunks.
4. Generate an embedding for each chunk.
5. Save embeddings, text, and source metadata.

Indexing is normally performed before users submit questions.

### 4.2 Query Process

1. Receive a user's question.
2. Generate an embedding for the question.
3. Compare the question embedding with stored chunk embeddings.
4. Retrieve the most relevant chunks.
5. Send the question and retrieved context to the language model.
6. Generate an answer supported by the retrieved information.
7. Return citations identifying the source documents.

## 5. Document Chunking and Overlap

Chunking determines how documents are divided into smaller sections.

For example, a document containing 2,000 characters could be divided into chunks of approximately 800 characters.

Overlap preserves some text from the end of one chunk at the beginning of the next chunk.

A possible configuration is:

- Chunk size: 800 characters.
- Overlap: 150 characters.

Overlap helps preserve information when an important explanation continues across a chunk boundary.

However, very small chunks may lose context, while very large chunks may contain irrelevant information.

## 6. Embeddings and Cosine Similarity

An embedding represents text as a numerical vector.

Two semantically related passages may have vectors that are close to each other even when they use different words.

Cosine similarity measures the angle between two vectors:

cosine_similarity(A, B) = (A · B) / (||A|| × ||B||)

A higher cosine similarity generally indicates greater directional similarity between the vectors.

## 7. Retrieval and Citations

A RAG system should retain the source filename and chunk identifier for every indexed passage.

When a passage is retrieved, this metadata can be included in the generated answer as a citation.

For example:

Answer: An AI agent can use external tools to perform actions.

Citations:
- Source: 04_tool_and_function_calling.md
- Chunk ID: 04_tool_and_function_calling.md_chunk_02

Citations make it possible to trace an answer back to the supporting document.

## 8. Handling Unsupported Questions

A reliable RAG system should not invent answers when its knowledge base does not contain supporting information.

If the retrieved passages do not provide sufficient evidence, the system should return:

"I don't know."

A similarity threshold and evidence-based answer instructions can help reduce unsupported responses.

## 9. Benefits and Limitations

Benefits:

- Uses external knowledge sources.
- Supports document-based question answering.
- Provides traceable citations.
- Allows knowledge sources to be updated without retraining a language model.
- Can work with private or specialized document collections.

Limitations:

- Poor document quality can reduce answer accuracy.
- Incorrect chunk sizes can affect retrieval.
- Embedding models may retrieve irrelevant passages.
- A language model may still produce unsupported statements.
- Retrieval does not guarantee that the generated answer is correct.

## 10. Conclusion

RAG combines document retrieval, embeddings, similarity search, and language model generation. A reliable implementation requires good document preparation, relevant retrieval, source tracking, and a mechanism for refusing unsupported questions.

## Sources

- Title: Retrieval-Augmented Generation (RAG)
- Organization: Microsoft Learn
- URL: https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview

- Title: Retrieval
- Organization: LangChain
- URL: https://docs.langchain.com/oss/python/langchain/retrieval
