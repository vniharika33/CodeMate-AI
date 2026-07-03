from typing import List

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


class RepositoryChunker:
    """
    Splits repository documents into smaller chunks.
    """

    def __init__(self):

        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
        )

    def chunk(self, documents: List[Document]) -> List[Document]:
        """
        Split repository documents into smaller chunks.
        """

        return self.text_splitter.split_documents(documents)