
from google import genai
from src.embeddings import get_client
from src.vector_store import retrieve_chunks


def generate_answer(question):
    client = get_client()

    relevant_chunks = retrieve_chunks(question)

    if not relevant_chunks:
        return "Please upload and process a document first."

    context = "\n\n".join(relevant_chunks)

    prompt = f"""
    Answer the question using only the provided document context.

    If the answer is not available in the context,
    clearly say that the information is not found
    in the uploaded document.

    Document Context:
    {context}

    Question:
    {question}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
