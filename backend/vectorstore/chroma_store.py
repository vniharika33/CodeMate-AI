from typing import List

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from tqdm import tqdm

import shutil
from pathlib import Path


class ChromaStore:
    """
    Handles storage and retrieval of repository embeddings.
    """

    _embedding_model = None

    def __init__(self):

        if ChromaStore._embedding_model is None:

            print("Loading embedding model...")

            ChromaStore._embedding_model = HuggingFaceEmbeddings(
                model_name="BAAI/bge-small-en-v1.5",
                model_kwargs={
                    "device": "cpu"
                },
                encode_kwargs={
                    "normalize_embeddings": True
                }
            )

        self.vector_store = Chroma(
            collection_name="repository",
            embedding_function=ChromaStore._embedding_model,
            persist_directory="../chroma_db",
        )

    def add_documents(
        self,
        documents: List[Document],
        batch_size: int = 500,
    ):
        """
        Adds documents to ChromaDB in batches.
        """

        total = len(documents)

        for i in tqdm(
            range(0, total, batch_size),
            desc="Indexing Chunks",
        ):

            batch = documents[i:i + batch_size]

            self.vector_store.add_documents(batch)

    def similarity_search(
        self,
        query: str,
        k: int = 5,
    ):

        return self.vector_store.similarity_search(
            query=query,
            k=k,
        )

    def clear(self):
        """
        Completely removes the persisted Chroma database.
        """

        db_path = Path("../chroma_db")

        if db_path.exists():
            shutil.rmtree(db_path)