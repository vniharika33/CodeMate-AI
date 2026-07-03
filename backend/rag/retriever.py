from vectorstore.chroma_store import ChromaStore


class RepositoryRetriever:

    def __init__(self):

        self.vector_store = ChromaStore()

    def retrieve(
        self,
        query: str,
        k: int = 5,
    ):
        """
        Retrieve the most relevant chunks.
        """

        return self.vector_store.similarity_search(
            query=query,
            k=k,
        )