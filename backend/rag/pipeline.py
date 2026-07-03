from rag.retriever import RepositoryRetriever
from langchain_core.prompts import PromptTemplate
from llm.gemini_client import GeminiClient


class RAGPipeline:
    """
    End-to-end Retrieval-Augmented Generation pipeline.
    """

    def __init__(self):

        self.retriever = RepositoryRetriever()

        self.llm = GeminiClient()

        self.prompt_template = PromptTemplate(
            input_variables=[
                "context",
                "question",
            ],
            template="""
        You are CodeMate-AI.

        You are an expert AI software engineering assistant.

        Your task is to answer questions about a GitHub repository.

        Use ONLY the repository context provided below.

        Instructions:

        1. Use only the repository context.
        2. Never hallucinate.
        3. If the answer is not found, reply:
        "I couldn't find that information in the indexed repository."
        4. Mention relevant filenames whenever possible.
        5. Combine information from multiple contexts if needed.
        6. Explain code step-by-step if requested.
        7. Use backticks when mentioning code elements.
        8. Keep answers concise and technically accurate.

        ==========================================================
        Repository Context
        ==========================================================

        {context}

        ==========================================================
        User Question
        ==========================================================

        {question}

        ==========================================================
        Answer
        ==========================================================
        """
        )

    def build_prompt(
        self,
        query: str,
        retrieved_documents,
    ):
        """
        Builds the prompt sent to the LLM.
        """

        sections = []

        for index, document in enumerate(retrieved_documents, start=1):

            section = f"""
    ==========================================================
    Context {index}

    File:
    {document.metadata["file_path"]}

    Extension:
    {document.metadata["extension"]}

    ----------------------------------------------------------

    {document.page_content}
    """

            sections.append(section)

        context = "\n".join(sections)

        prompt = self.prompt_template.format(
            context=context,
            question=query,
        )

        return prompt

    def ask(
        self,
        question: str,
    ) -> str:
        """
        Answers a repository question using RAG.
        """

        documents = self.retriever.retrieve(question)

        prompt = self.build_prompt(
            question,
            documents,
        )

        answer = self.llm.generate(prompt)

        return answer