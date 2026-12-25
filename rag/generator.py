
import json
import os

from dotenv import load_dotenv
from groq import Groq, APIError


load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=api_key)


def generate_answer(question, retrieved_chunks):
    """Generate an answer with validated source and chunk citations."""

    context_parts = []

    for chunk in retrieved_chunks:
        context_parts.append(
            "Source: " + chunk["source"] + "\n"
            "Chunk ID: " + chunk["chunk_id"] + "\n"
            "Content: " + chunk["text"]
        )

    context = "\n\n---\n\n".join(context_parts)

    system_prompt = """
You are a question-answering assistant.

Answer the question using ONLY the supplied context.

Rules:
- Never use outside knowledge.
- Never invent facts.
- Give a clear and concise answer.
- Cite only chunks that directly support your answer.
- Use the exact source filenames and chunk IDs supplied.
- Include all relevant items when asked for components, categories, steps, or lists.
- Prioritize detailed explanations over general summaries.
- If the context does not contain the answer, use this exact answer:
  The answer is not covered in the knowledge base.
- For an uncovered answer, citations must be an empty list.
- Return one valid JSON object only.
- Do not include Markdown code fences or additional text.

Required JSON structure:
{
  "answer": "Your answer here",
  "citations": [
    {
      "source": "filename.md",
      "chunk_id": "filename.md::chunk-001"
    }
  ]
}
"""

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": (
                        "CONTEXT:\n"
                        + context
                        + "\n\nQUESTION:\n"
                        + question
                    )
                }
            ],
            temperature=0,
            max_completion_tokens=4096
        )

        response_text = response.choices[0].message.content

        if not response_text:
            raise ValueError("The AI model returned an empty response.")

        # First, try to parse the complete response as JSON.
        try:
            result = json.loads(response_text)

        except json.JSONDecodeError:
            # If extra text surrounds the JSON, extract the JSON object.
            start = response_text.find("{")
            end = response_text.rfind("}")

            if start == -1 or end == -1 or end <= start:
                raise ValueError("No valid JSON object was returned.")

            result = json.loads(response_text[start:end + 1])

        if not isinstance(result, dict):
            raise ValueError("The AI response must be a JSON object.")

        if "answer" not in result or "citations" not in result:
            raise ValueError("The AI response is missing required fields.")

        if not isinstance(result["answer"], str):
            raise ValueError("The answer must be text.")

        if not isinstance(result["citations"], list):
            raise ValueError("Citations must be a list.")

    except (json.JSONDecodeError, ValueError, APIError) as error:
        print(f"\nAnswer generation error: {error}")
        return {
            "answer": "The answer could not be generated reliably. Please try again.",
            "citations": []
        }

    # Only allow citations from retrieved chunks.
    valid_citations = {
        (chunk["source"], chunk["chunk_id"])
        for chunk in retrieved_chunks
    }

    verified_citations = []

    for citation in result["citations"]:
        if not isinstance(citation, dict):
            continue

        citation_pair = (
            citation.get("source"),
            citation.get("chunk_id")
        )

        if citation_pair in valid_citations:
            verified_citations.append({
                "source": citation_pair[0],
                "chunk_id": citation_pair[1]
            })

    result["citations"] = verified_citations

    return result
