
import os
from google import genai


def get_client():
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing")

    return genai.Client(api_key=api_key)


def generate_embeddings(texts):
    client = get_client()

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=texts
    )

    return [item.values for item in response.embeddings]


def generate_query_embedding(text):
    embeddings = generate_embeddings([text])
    return embeddings[0]
