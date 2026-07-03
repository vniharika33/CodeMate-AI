from rag.retriever import RepositoryRetriever

retriever = RepositoryRetriever()

results = retriever.retrieve(
    "How does authentication work?"
)

print(f"Retrieved {len(results)} chunks\n")

print(results[0].metadata)

print()

print(results[0].page_content[:600])