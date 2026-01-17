from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List, Dict
import faiss

class Retriever:

    def __init__(self):
        self.embedder = SentenceTransformer("all-MiniLM-L6-v2")
        

    def embed_chunks(self, chunks: List[Dict]):
        texts = [c["text"] for c in chunks]
        embeddings = self.embedder.encode(texts, normalize_embeddings=True)

        for chunk, emb in zip(chunks, embeddings):
            chunk["embedding"] = emb

        return chunks
    
    def build_index(self, chunks: List[Dict]):
        dim = len(chunks[0]["embedding"])
        index = faiss.IndexFlatIP(dim)

        vectors = np.array([c["embedding"] for c in chunks]).astype("float32")
        index.add(vectors)

        return index
    
    def retrieve_chunks(self, query: str, index, chunks: List[Dict], top_k=5):
        q_emb = self.embedder.encode([query], normalize_embeddings=True).astype("float32")
        scores, indices = index.search(q_emb, top_k)

        results = [chunks[i] for i in indices[0]]
        return [c["text"] for c in results]