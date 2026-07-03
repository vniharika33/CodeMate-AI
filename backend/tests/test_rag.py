from rag.pipeline import RAGPipeline

pipeline = RAGPipeline()

response = pipeline.ask(
    "How does RecursiveCharacterTextSplitter work?"
)

print("\n" + "=" * 80)
print("ANSWER")
print("=" * 80)
print(response)