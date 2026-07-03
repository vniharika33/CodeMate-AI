from pathlib import Path

from github.repo_loader import RepositoryLoader
from parser.repository_parser import RepositoryParser
from parser.chunker import RepositoryChunker
from vectorstore.chroma_store import ChromaStore


class RepositoryService:

    def __init__(self):

        self.loader = RepositoryLoader()

        self.parser = RepositoryParser()

        self.chunker = RepositoryChunker()

        self.vector_store = ChromaStore()

    def index_repository(self, repo_url: str):
        """
        Clone, parse, chunk and index a GitHub repository.
        """

        print("Cloning repository...")

        repository_path = self.loader.clone_repository(repo_url)

        print("Parsing repository...")

        documents = self.parser.parse(repository_path)

        print(f"Parsed {len(documents)} documents.")

        print("Chunking documents...")

        chunks = self.chunker.chunk(documents)

        chunks = chunks[:500]

        print(f"Created {len(chunks)} chunks.")

        print("Clearing old vector database...")

        self.vector_store.clear()

        print("Creating new vector database...")

        self.vector_store = ChromaStore()

        print("Adding chunks to ChromaDB...")

        self.vector_store.add_documents(chunks)

        print("Repository indexed successfully!")