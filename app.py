
import os
import streamlit as st
from dotenv import load_dotenv

from src.document_processor import extract_text_from_pdf, split_text
from src.vector_store import store_chunks
from src.rag_pipeline import generate_answer

load_dotenv()
# Support Streamlit Cloud Secrets
try:
    cloud_key = st.secrets.get("GEMINI_API_KEY")
    if cloud_key:
        os.environ["GEMINI_API_KEY"] = cloud_key
except Exception:
    pass


st.set_page_config(
    page_title="RAG Document Q&A Chatbot",
    page_icon="📚",
    layout="wide"
)

st.title("📚 RAG Document Q&A Chatbot")
st.write("Upload a PDF and ask questions based on its content.")

if "document_processed" not in st.session_state:
    st.session_state.document_processed = False

if "messages" not in st.session_state:
    st.session_state.messages = []

uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"]
)

if uploaded_file is not None:
    if st.button("Process Document"):
        try:
            with st.spinner("Reading and processing PDF..."):
                uploaded_file.seek(0)
                extracted_text = extract_text_from_pdf(uploaded_file)

                if not extracted_text.strip():
                    st.error("No readable text found in this PDF.")
                else:
                    chunks = split_text(extracted_text)
                    store_chunks(chunks)

                    st.session_state.document_processed = True
                    st.session_state.messages = []

                    st.success(
                        f"Document processed successfully! "
                        f"{len(chunks)} chunks created."
                    )

        except Exception as e:
            st.error(f"Processing error: {e}")

if st.session_state.document_processed:
    st.divider()
    st.subheader("💬 Ask Questions")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Ask something about your PDF...")

    if question:
        st.session_state.messages.append(
            {"role": "user", "content": question}
        )

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("Finding relevant information..."):
                try:
                    answer = generate_answer(question)
                    st.markdown(answer)

                    st.session_state.messages.append(
                        {"role": "assistant", "content": answer}
                    )

                except Exception as e:
                    st.error(f"Error generating answer: {e}")

else:
    st.info("Upload a PDF and click Process Document to begin.")
