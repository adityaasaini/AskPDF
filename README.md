# AskMyPDF 🔍

> A RAG-powered chatbot that answers questions **strictly from uploaded PDF content** — no hallucinations, zero extra context.

[![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)](https://python.org)
[![Groq](https://img.shields.io/badge/Groq-LLM%20API-orange?style=flat-square)](https://groq.com)
[![RAG](https://img.shields.io/badge/Architecture-RAG-purple?style=flat-square)]()
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)]()

---

## What is AskMyPDF?

AskMyPDF is a **Retrieval Augmented Generation (RAG)** based chatbot.

You upload any PDF — the system reads it, understands it, and answers your questions **only from that document**. It will never make up answers or pull information from outside the PDF.

---

## How It Works

```
User uploads PDF
       ↓
PDF is parsed & split into chunks
       ↓
Chunks are stored as embeddings (vector store)
       ↓
User asks a question
       ↓
Relevant chunks are retrieved from vector store
       ↓
Groq LLM generates answer ONLY from retrieved chunks
       ↓
Exact, precise answer — nothing extra
```

---

## Features

- **Strict PDF-only answers** — no hallucinations, no outside knowledge
- **Fast responses** — powered by Groq's ultra-fast LLM inference
- **Any PDF supported** — books, research papers, manuals, notes
- **RAG Architecture** — industry-standard approach used in production AI systems
- **Clean chat interface** — simple and easy to use

---

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.10+ |
| LLM API | Groq (LLaMA / Mixtral) |
| RAG Framework | LangChain |
| Vector Store | FAISS / ChromaDB |
| PDF Parsing | PyPDF2 / pdfplumber |
| Frontend | Streamlit |

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/adityaasaini/AskMyPDF.git
cd AskMyPDF
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up environment variables

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your free Groq API key at: [console.groq.com](https://console.groq.com)

### 4. Run the app

```bash
streamlit run app.py
```

### 5. Open in browser

```
http://localhost:8501
```

---

## Usage

1. Open the app in your browser
2. Upload any PDF file
3. Wait for the document to be processed
4. Ask any question related to the PDF
5. Get precise answers — only from your document

---

## Project Structure

```
AskMyPDF/
├── app.py                  # Main Streamlit app
├── rag/
│   ├── loader.py           # PDF loading & parsing
│   ├── chunker.py          # Text chunking logic
│   ├── embeddings.py       # Vector store creation
│   └── retriever.py        # RAG retrieval & response
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variables template
└── README.md
```

---

## What is RAG?

**RAG (Retrieval Augmented Generation)** is an AI architecture that:

1. **Retrieves** relevant information from a knowledge source (your PDF)
2. **Augments** the prompt with that retrieved context
3. **Generates** a response strictly based on that context

This ensures the AI only answers from your document — making it accurate, reliable, and hallucination-free.

---

## Mobile App

AskMyPDF is also available as an **Android mobile app** built with React Native.

- Upload PDFs directly from your phone
- Ask questions on the go
- Same RAG-powered responses — strictly from your document
- Works on any Android device


---



> Replace this with your actual deployed link once available.

---

## Connect

**Aditya Saini** — Java & Python Backend Developer

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/aditya-saini-98787b295)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black?style=flat-square&logo=github)](https://github.com/adityaasaini)
[![Portfolio](https://img.shields.io/badge/Portfolio-Visit-orange?style=flat-square)](https://adityasaini-dev.onrender.com)

---

## License

This project is licensed under the MIT License.

---

