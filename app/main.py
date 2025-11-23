from fastapi import FastAPI, UploadFile
from .ingest import load_pdfs, chunk_text
from .embedder import embed_text
from .vectorstore import save_index
from .rag import rag_query
from .agent import agent
import faiss
import numpy as np

app = FastAPI()

@app.post("/ingest")
async def ingest_doc(file: UploadFile):
    data = await file.read()
    text = data.decode("utf-8")
    chunks = chunk_text(text)
    embeddings = embed_text(chunks)

    dim = len(embeddings[0])
    index = faiss.IndexFlatL2(dim)

    index.add(np.array(embeddings).astype("float32"))
    save_index(index, chunks)

    return {"chunks": len(chunks)}

@app.get("/rag")
def rag(q: str):
    return {"answer": rag_query(q)}

@app.get("/agent")
def agent_api(task: str):
    return agent(task)
