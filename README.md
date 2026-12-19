
# RAG Document Q&A Chatbot

A Retrieval-Augmented Generation application that allows users to upload PDF documents and ask questions based on their content.

## Features
- PDF text extraction
- Text chunking
- Gemini embeddings
- ChromaDB vector storage
- Semantic similarity retrieval
- Gemini-powered document Q&A

## Technologies
- Python
- Streamlit
- Google Gemini API
- ChromaDB
- PyPDF

## Workflow
PDF Upload → Text Extraction → Chunking → Embeddings → Vector Database → Retrieval → LLM Answer

## Installation

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

## API Configuration

Add your Gemini API key to a local `.env` file.

## Project Purpose

This project demonstrates Retrieval-Augmented Generation (RAG), embeddings, semantic search, document processing and vector databases.
## How to Use
1. Run the application.
2. Upload a PDF document.
3. Click Process Document.
4. Enter a question related to the uploaded PDF.
5. View the answer generated using Gemini.

## Security
- Keep your Gemini API key private.
- Store the API key in the local `.env` file.
- Never upload `.env` to GitHub.