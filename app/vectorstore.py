import faiss
import numpy as np
import os
import pickle

INDEX_FILE = "embeddings/faiss.index"
DOC_FILE = "embeddings/docs.pkl"

def save_index(index, docs):
    faiss.write_index(index, INDEX_FILE)
    with open(DOC_FILE, "wb") as f:
        pickle.dump(docs, f)

def load_index():
    if not os.path.exists(INDEX_FILE):
        return None, []
    index = faiss.read_index(INDEX_FILE)
    with open(DOC_FILE, "rb") as f:
        docs = pickle.load(f)
    return index, docs
