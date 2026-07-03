from pathlib import Path

from parser.repository_parser import RepositoryParser
from parser.chunker import RepositoryChunker
from vectorstore.chroma_store import ChromaStore

parser = RepositoryParser()
chunker = RepositoryChunker()
store = ChromaStore()

documents = parser.parse(Path("../repos/langchain"))
chunks = chunker.chunk(documents)
chunks = chunks[:500]

print(f"Adding {len(chunks)} chunks...")

store.clear()

store = ChromaStore()

store.add_documents(chunks)

print("Indexing completed!")

results = store.similarity_search(
    "How does authentication work?"
)

print("\nTop Result:\n")

print(results[0].metadata)

print(results[0].page_content[:500])