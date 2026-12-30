Chat With Your Documents

An AI-powered PDF question-answering application built using Retrieval-Augmented Generation (RAG). Users can upload PDF documents and ask questions to receive context-based answers using Google's Gemini API.

Project Overview

Chat With Your Documents allows users to interact with PDF documents through a conversational AI interface.

Instead of relying only on the language model's existing knowledge, the application retrieves relevant information from the uploaded document before generating answers.

Features

-  Upload and process PDF documents.
-  Automatic text extraction and chunking.
-  Generate text embeddings using Sentence Transformers.
-  Store and search embeddings using FAISS.
-  Retrieve relevant document chunks.
-  Generate context-based answers using Gemini API.
-  Interactive chat interface.
-  Clear chat history.

Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Streamlit | Web application interface |
| Google Gemini API | AI answer generation |
| Sentence Transformers | Text embeddings |
| FAISS | Vector similarity search |
| PyPDF | PDF text extraction |
| NumPy | Numerical operations |

RAG Workflow

The application follows this workflow:

1. Upload a PDF document.
2. Extract text using PyPDF.
3. Split extracted text into smaller chunks.
4. Generate embeddings using Sentence Transformers.
5. Store embeddings in the FAISS vector database.
6. Convert the user's question into an embedding.
7. Retrieve the most relevant document chunks.
8. Send the retrieved context and question to Gemini.
9. Generate an answer based on the document context.

Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd chat_with_your_Documents
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API Key

Create a folder named `.streamlit`.

Inside it, create `secrets.toml` and add:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Never share or upload your actual API key.

### 7. Run the application

```bash
streamlit run app.py
```

Project Structure

```text
chat_with_your_Documents/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── .streamlit/
    └── secrets.toml
```
 Learning Outcomes

Through this project, I explored:

- Retrieval-Augmented Generation (RAG).
- Text embeddings and semantic similarity.
- Document chunking techniques.
- Vector databases and FAISS.
- LLM API integration.
- Building AI-powered applications using Python and Streamlit.

Author

Cheryl Sandra

B.Tech – Artificial Intelligence and Data Science

---

Built with Python, Streamlit, FAISS and Google Gemini API.
