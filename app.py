import streamlit as st
import os
import faiss
import numpy as np

from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from google import genai

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Chat With Your Documents",
    page_icon="📚",
    layout="wide"
)

# APPLICATION TITLE
st.title("📚 Chat With Your Documents")
st.write("Upload your PDF and ask questions using AI.")

# GEMINI API CONFIGURATION
api_key = st.secrets.get("GEMINI_API_KEY", os.getenv("GEMINI_API_KEY"))

if not api_key:
    st.error("Gemini API key is missing. Configure GEMINI_API_KEY in Streamlit secrets.")
    st.stop()

client = genai.Client(api_key=api_key)

# LOAD EMBEDDING MODEL
@st.cache_resource
def load_embedding_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

model = load_embedding_model()

# SESSION STATE
if "messages" not in st.session_state:
    st.session_state.messages = []

if "chunks" not in st.session_state:
    st.session_state.chunks = []

if "index" not in st.session_state:
    st.session_state.index = None

if "document_name" not in st.session_state:
    st.session_state.document_name = None

# SIDEBAR
st.sidebar.title("⚙️ Settings")

if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

if st.sidebar.button("🔄 Reset Application"):
    st.session_state.messages = []
    st.session_state.chunks = []
    st.session_state.index = None
    st.session_state.document_name = None
    st.rerun()

# PDF UPLOAD
st.subheader("📂 Upload Your Document")

uploaded_file = st.file_uploader(
    "Choose a PDF file",
    type=["pdf"]
)

# EXTRACT TEXT
def extract_text(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text

# SPLIT TEXT INTO CHUNKS
def split_text(text, chunk_size=500, overlap=50):
    words = text.split()
    chunks = []

    for i in range(0, len(words), chunk_size - overlap):
        chunk = " ".join(words[i:i + chunk_size])

        if chunk.strip():
            chunks.append(chunk)

    return chunks

# CREATE VECTOR DATABASE
def create_vector_database(chunks):
    embeddings = model.encode(
        chunks,
        convert_to_numpy=True
    ).astype("float32")

    faiss.normalize_L2(embeddings)

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)
    index.add(embeddings)

    return index

# PROCESS DOCUMENT
if uploaded_file is not None:

    if st.session_state.document_name != uploaded_file.name:

        with st.spinner("Processing your document..."):

            extracted_text = extract_text(uploaded_file)

            if not extracted_text.strip():
                st.error("No readable text found in this PDF.")
                st.stop()

            chunks = split_text(extracted_text)

            if not chunks:
                st.error("Unable to create document chunks.")
                st.stop()

            index = create_vector_database(chunks)

            st.session_state.chunks = chunks
            st.session_state.index = index
            st.session_state.document_name = uploaded_file.name
            st.session_state.messages = []

        st.success("Document processed successfully!")

    else:
        st.success(f"Document ready: {uploaded_file.name}")

# CHAT SECTION
if st.session_state.index is not None:

    st.divider()

    st.subheader("💬 Ask Questions About Your Document")

    # DISPLAY CHAT HISTORY
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # USER INPUT
    user_question = st.chat_input("Ask something about your PDF...")

    if user_question:

        st.session_state.messages.append({
            "role": "user",
            "content": user_question
        })

        with st.chat_message("user"):
            st.markdown(user_question)

        with st.chat_message("assistant"):

            with st.spinner("Searching document and generating answer..."):

                # CREATE QUESTION EMBEDDING
                question_embedding = model.encode(
                    [user_question],
                    convert_to_numpy=True
                ).astype("float32")

                faiss.normalize_L2(question_embedding)

                # SEARCH RELEVANT CHUNKS
                distances, indices = st.session_state.index.search(
                    question_embedding,
                    min(3, len(st.session_state.chunks))
                )

                relevant_chunks = [
                    st.session_state.chunks[i]
                    for i in indices[0]
                    if i >= 0
                ]

                context = "\n\n".join(relevant_chunks)

                prompt = f"""
You are a helpful AI document assistant.

Answer the user's question using the provided document context.

If the answer is not available in the document,
clearly say that the information was not found.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{user_question}

Provide a clear and accurate answer.
"""

                try:

                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=prompt
                    )

                    answer = response.text or "No response generated."

                except Exception as e:

                    answer = f"An error occurred: {str(e)}"

                st.markdown(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

else:

    st.info("👆 Upload a PDF document to start chatting!")