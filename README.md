Here’s a well-structured `README.md` you can use for your project. It explains the purpose, setup, and usage of the code you shared:

```markdown
# 📘 LightRAG PDF Ingestion & Querying

This project demonstrates how to build a **Retrieval-Augmented Generation (RAG)** pipeline using [LightRAG](https://github.com/lightrag) with OpenAI embeddings and LangChain text splitters. It ingests PDF documents, chunks them into manageable pieces, stores them in a vector database, and enables **hybrid search queries** powered by GPT-4o-mini.

---

## 🚀 Features
- Load and preprocess PDF documents using **PyMuPDF (`fitz`)**.
- Chunk text with **LangChain RecursiveCharacterTextSplitter**.
- Store embeddings and metadata in **LightRAG**.
- Perform **hybrid search queries** (semantic + keyword).
- Asynchronous query execution for efficiency.

---

## 📂 Project Structure
```
.
├── content/                     # Working directory for LightRAG storage
├── Introduction to Machine Learning with Python.pdf
├── main.py                      # PDF ingestion & indexing script
├── query.py                     # Query execution script
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd <your-repo>
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

**Requirements:**
- `lightrag`
- `langchain-community`
- `langchain-text-splitters`
- `PyMuPDF`
- `python-dotenv`
- `openai`

### 3. Environment Variables
Create a `.env` file in the project root and add your OpenAI API key:
```
OPENAI_API_KEY=your_openai_api_key_here
```

---

## 📖 Usage

### Step 1: Index PDF Content
Run the ingestion script to process and store chunks:
```bash
python main.py
```

This will:
- Load `Introduction to Machine Learning with Python.pdf`
- Extract text from all pages
- Split into chunks of 1000 characters (with 100 overlap)
- Insert the first 200 chunks into LightRAG storage

### Step 2: Query the Knowledge Base
Run the query script to perform hybrid search:
```bash
python query.py
```

Example output:
```
Executing Hybrid Search Query...

--- Answer ---
Anaconda is a distribution of Python and R for scientific computing...
```

---

## 🛠️ Code Overview

### Ingestion (`main.py`)
- Initializes LightRAG with GPT-4o-mini and OpenAI embeddings
- Extracts text from PDF
- Splits into chunks
- Inserts chunks into vector store

### Querying (`query.py`)
- Re-instantiates LightRAG pointing to the same working directory
- Loads existing graph from disk
- Executes hybrid search query asynchronously

---

## 📌 Notes
- Adjust `TEXT_CHUNK_SIZE` and `TEXT_CHUNK_OVERLAP` for different document types.
- Limit chunks (`texts[:200]`) during testing to save resources.
- Replace `"Introduction to Machine Learning with Python.pdf"` with your own PDF file.

---

## ✅ Example Queries
```python
rag.query("What is Anaconda?", param=QueryParam(mode="hybrid"))
```

or asynchronously:
```python
await rag.aquery("Explain supervised learning", param=QueryParam(mode="hybrid"))
```

---

## 📜 License
This project is for educational purposes. Adapt and extend it for your own RAG-based applications.
```
