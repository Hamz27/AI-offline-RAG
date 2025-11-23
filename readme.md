Deskripsi, fitur, struktur folder, cara install, cara run, dan tips.

---

# 📝 **README.md**

# Offline RAG + Agentic AI

Project ini adalah **AI Assistant Offline** yang menggunakan:

- **Ollama** (Local LLM: Llama3, Gemma, Mistral, dll.)  
- **FAISS** (Vector Database lokal)  
- **SentenceTransformers** (Embeddings lokal)  
- **FastAPI** (API server)  
- **Docker** (opsional deployment)

Semua berjalan **100% offline**, tanpa biaya API.

---

## ⚡ Fitur

1. **Ingest dokumen PDF / teks lokal**
2. **Chunking dokumen**
3. **Generate embedding lokal** (SentenceTransformers)
4. **Simpan embedding ke FAISS**
5. **Retrieval-Augmented Generation (RAG)**
6. **Agentic AI** (Planner → Executor → Feedback) menggunakan Ollama
7. **FastAPI server** untuk RAG & Agent
8. **Docker deployment** optional

---

## 📂 Struktur Folder
```
ai-offline-rag/
│
├── app/
│   ├── ingest.py         # PDF / text ingestion + chunking
│   ├── embedder.py       # SentenceTransformer embedding
│   ├── vectorstore.py    # FAISS index management
│   ├── rag.py            # RAG query pipeline
│   ├── agent.py          # Agentic AI planner-executor-feedback
│   ├── main.py           # FastAPI server
│
├── data/
│   └── docs/             # PDF / text documents
│
├── embeddings/
│   └── (FAISS index + docs.pkl)
│
├── requirements.txt
├── Dockerfile
└── README.md
```
---

## 🛠️ Instalasi

1. Clone repository:

```bash
git clone https://github.com/username/ai-offline-rag.git
cd ai-offline-rag
````

2. Buat virtual environment dan aktifkan:

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Install Ollama (Local LLM):

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama pull llama3
```

---

## ▶ Menjalankan FastAPI (dev mode)

```bash
uvicorn app.main:app --reload
```

Buka browser:

```
http://127.0.0.1:8000/docs
```

### Endpoint:

| Endpoint           | Method | Fungsi                                    |
| ------------------ | ------ | ----------------------------------------- |
| `/ingest`          | POST   | Upload PDF / text dan generate embedding  |
| `/rag?q=QUERY`     | GET    | RAG (retrieval + LLM response)            |
| `/agent?task=TASK` | GET    | Agentic AI: planner → executor → feedback |

---

## ✅ Tips

* Embedding menggunakan **SentenceTransformers**, LLM menggunakan **Ollama**.
* Tambahkan PDF ke `data/docs/` sebelum ingest.

---

## 📌 Referensi

* [Ollama](https://ollama.com)
* [FAISS](https://faiss.ai)
* [SentenceTransformers](https://www.sbert.net/)
* [FastAPI](https://fastapi.tiangolo.com/)

---

## 💡 Notes

* Project ini sepenuhnya offline dan **bebas biaya**.
* Cocok untuk eksperimen AI, RAG, atau agentic AI tanpa koneksi internet.
* Dapat dikembangkan menjadi **multi-agent system** atau **web chat UI**.

---

## 🧑‍💻 Author

GitHub: [Hamz27](https://github.com/Hamz27)
