from pathlib import Path

from parser.repository_parser import RepositoryParser
from parser.chunker import RepositoryChunker

parser = RepositoryParser()
chunker = RepositoryChunker()

documents = parser.parse(Path("../repos/langchain"))

chunks = chunker.chunk(documents)

print(f"Documents : {len(documents)}")
print(f"Chunks    : {len(chunks)}")

print("\nFirst Chunk Metadata:\n")
print(chunks[0].metadata)

print("\nFirst Chunk:\n")
print(chunks[0].page_content[:500])