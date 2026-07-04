# 🤖 CodeMate-AI

> **AI-powered GitHub Repository Assistant using Retrieval-Augmented Generation (RAG), LangChain, ChromaDB, HuggingFace Embeddings, and Google Gemini.**

CodeMate-AI allows users to **index any GitHub repository** and ask natural language questions about its codebase. Instead of manually browsing hundreds of files, the assistant retrieves the most relevant code snippets using semantic search and generates grounded answers using Google's Gemini LLM.

---

## 🚀 Features

- 📂 Index any public GitHub repository
- 🔍 Semantic code search using vector embeddings
- 🧠 Retrieval-Augmented Generation (RAG)
- 🤖 AI-powered repository question answering using Gemini
- 📑 Automatic repository parsing and code chunking
- 💾 Persistent vector database using ChromaDB
- 💬 ChatGPT-style Streamlit interface
- 🚫 Grounded responses to reduce hallucinations

---

# 🏗️ Architecture

```
                     GitHub Repository
                             │
                             ▼
                  Repository Loader (GitPython)
                             │
                             ▼
                    Repository Parser
                             │
                             ▼
                     Document Cleaner
                             │
                             ▼
                     Text Chunking
                             │
                             ▼
            HuggingFace Embedding Model
             (BAAI/bge-small-en-v1.5)
                             │
                             ▼
                      Chroma Vector DB
                             │
               ┌─────────────┴─────────────┐
               │                           │
               ▼                           ▼
          User Question          Similarity Search
                                           │
                                           ▼
                                   Relevant Chunks
                                           │
                                           ▼
                                   Prompt Builder
                                           │
                                           ▼
                                  Google Gemini
                                           │
                                           ▼
                                    Final Answer
```

---

# ⚙️ Tech Stack

| Category | Technologies |
|----------|--------------|
| Language | Python |
| Frontend | Streamlit |
| LLM | Google Gemini |
| Framework | LangChain |
| Vector Database | ChromaDB |
| Embedding Model | BAAI/bge-small-en-v1.5 |
| Repository Loader | GitPython |
| Version Control | Git + GitHub |

---

# 📂 Project Structure

```
CodeMate-AI/

├── backend/
│   ├── github/
│   ├── parser/
│   ├── rag/
│   ├── services/
│   ├── vectorstore/
│   ├── llm/
│   ├── tests/
│   └── requirements.txt
│
├── frontend/
│   ├── app.py
│   └── components/
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

# 📸 Screenshots

## Chat Interface


<img width="1600" height="843" alt="image" src="https://github.com/user-attachments/assets/7052ed4b-4fe4-43f7-bb4b-144ea3b90a4a" />


---

# 🔧 Installation

## Clone the repository

```bash
git clone https://github.com/vniharika33/CodeMate-AI.git

cd CodeMate-AI
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file inside the backend directory.

```
GOOGLE_API_KEY=YOUR_API_KEY
```

---

# ▶️ Running the Project

Navigate to the frontend directory.

```bash
cd frontend
```

Run the Streamlit application.

```bash
streamlit run app.py
```

---

# 💻 Usage

### Step 1

Paste any public GitHub repository URL.

Example:

```
https://github.com/langchain-ai/langchain
```

---

### Step 2

Click

```
📥 Index Repository
```

The repository is:

- cloned
- parsed
- cleaned
- chunked
- embedded
- stored in ChromaDB

---

### Step 3

Ask questions like:

```
How does RecursiveCharacterTextSplitter work?
```

```
Explain the project architecture.
```

```
Where is authentication implemented?
```

```
How are text splitters organized?
```

The assistant retrieves relevant code and generates a grounded response using Gemini.

---

# 📈 Future Improvements

- Repository summaries
- Multi-repository indexing
- Repository comparison
- Support for additional LLM providers
- Source citations with clickable file links
- Docker deployment

---


# 👩‍💻 Author

**Niharika V**

