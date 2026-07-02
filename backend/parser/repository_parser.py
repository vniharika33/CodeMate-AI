from pathlib import Path
from typing import List
from parser.file_utils import should_ignore
from langchain_core.documents import Document


class RepositoryParser:

    def __init__(self):

        self.supported_extensions = {
            ".py",
            ".js",
            ".ts",
            ".jsx",
            ".tsx",
            ".cpp",
            ".c",
            ".java",
            ".md",
            ".txt",
            ".json",
            ".yaml",
            ".yml",
        }

        self.ignore_dirs = {
            ".git",
            "__pycache__",
            "node_modules",
            "venv",
            ".venv",
            "dist",
            "build",
            ".idea",
            ".vscode",
        }

        

    def parse(self, repository_path: Path) -> List[Document]:
            """
            Parse an entire repository into LangChain Documents.
            """

            documents = []

            for file_path in repository_path.rglob("*"):

                if not file_path.is_file():
                    continue
                
                if should_ignore(file_path, self.ignore_dirs):
                    continue

                if file_path.suffix not in self.supported_extensions:
                    continue

                try:
                    content = file_path.read_text(
                        encoding="utf-8",
                        errors="ignore"
                    )
                except Exception:
                    continue

                documents.append(
                    Document(
                        page_content=content,
                        metadata={
                            "file_name": file_path.name,
                            "file_path": str(file_path.relative_to(repository_path)),
                            "extension": file_path.suffix,
                        },
                    )
                )

            return documents