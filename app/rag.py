import numpy as np
from .embedder import embed_text
from .vectorstore import load_index
import subprocess
import json

def ask_ollama(prompt):
    result = subprocess.run(
        ["ollama", "run", "llama3"],
        input=prompt.encode("utf-8"),
        stdout=subprocess.PIPE
    )
    return result.stdout.decode()

def rag_query(query):
    q_emb = np.array(embed_text([query])[0]).astype("float32")

    index, docs = load_index()
    D, I = index.search(np.array([q_emb]), 3)

    context = "\n".join([docs[i] for i in I[0]])

    prompt = f"""
Gunakan konteks berikut untuk menjawab dengan jelas:

Konteks:
{context}

Pertanyaan:
{query}

Jawaban:
    """

    return ask_ollama(prompt)
