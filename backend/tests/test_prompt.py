from rag.pipeline import RAGPipeline

pipeline = RAGPipeline()

documents = pipeline.retriever.retrieve(
    "How does RecursiveCharacterTextSplitter work?"
)

prompt = pipeline.build_prompt(
    "How does RecursiveCharacterTextSplitter work?",
    documents,
)

print(prompt)