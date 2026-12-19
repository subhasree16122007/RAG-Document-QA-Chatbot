
import chromadb
from src.embeddings import (
    generate_embeddings,
    generate_query_embedding
)

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="rag_documents"
)


def store_chunks(chunks):
    if not chunks:
        raise ValueError("No text chunks available")

    existing = collection.get()

    if existing["ids"]:
        collection.delete(ids=existing["ids"])

    embeddings = generate_embeddings(chunks)

    ids = [f"chunk_{i}" for i in range(len(chunks))]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings
    )


def retrieve_chunks(question, top_k=3):
    query_embedding = generate_query_embedding(question)

    total = collection.count()

    if total == 0:
        return []

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, total)
    )

    return results["documents"][0]
