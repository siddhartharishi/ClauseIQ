from typing import Any

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

from backend.app.services.text_chunker import chunk_document


class ContractRetriever:

    def __init__(self):
        self.embedding_model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        self.index = None
        self.chunks = []

    def index_document(
        self,
        pages: list[dict[str, Any]],
    ) -> int:

        self.chunks = chunk_document(
            pages=pages,
            chunk_size=12000,
            overlap_pages=1,
        )

        if not self.chunks:
            raise ValueError("No document chunks available.")

        texts = [
            chunk["text"]
            for chunk in self.chunks
        ]

        embeddings = self.embedding_model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True,
        )

        embeddings = np.asarray(
            embeddings,
            dtype=np.float32,
        )

        self.index = faiss.IndexFlatIP(
            embeddings.shape[1]
        )

        self.index.add(embeddings)

        return len(self.chunks)

    def retrieve(
        self,
        question: str,
        top_k: int = 4,
    ) -> list[dict[str, Any]]:

        if self.index is None:
            raise ValueError(
                "No document has been indexed."
            )

        if not question.strip():
            raise ValueError("Question cannot be empty.")

        query_embedding = self.embedding_model.encode(
            [question],
            convert_to_numpy=True,
            normalize_embeddings=True,
        )

        query_embedding = np.asarray(
            query_embedding,
            dtype=np.float32,
        )

        k = min(top_k, len(self.chunks))

        scores, indices = self.index.search(
            query_embedding,
            k,
        )

        results = []

        for score, index in zip(scores[0], indices[0]):

            if index < 0:
                continue

            chunk = self.chunks[index]

            results.append({
                "chunk_id": chunk["chunk_id"],
                "text": chunk["text"],
                "start_page": chunk["start_page"],
                "end_page": chunk["end_page"],
                "page_numbers": chunk["page_numbers"],
                "similarity_score": float(score),
            })

        return results