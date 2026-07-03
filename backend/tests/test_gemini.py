from llm.gemini_client import GeminiClient

llm = GeminiClient()

response = llm.generate(
    "Explain what Retrieval-Augmented Generation is in 3 sentences."
)

print(response)