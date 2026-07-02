from pathlib import Path

from parser.repository_parser import RepositoryParser


parser = RepositoryParser()

documents = parser.parse(
    Path("../repos/langchain")
)

print(f"Total Documents: {len(documents)}")

print("\nFirst Document Metadata:\n")

print(documents[0].metadata)

print("\nFirst 500 Characters:\n")

print(documents[0].page_content[:500])