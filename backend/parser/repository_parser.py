from pathlib import Path
from typing import List
from parser.file_utils import (
    should_ignore,
    should_ignore_file,
)
from langchain_core.documents import Document



class RepositoryParser:

    def __init__(self):

        self.minimum_content_length = 20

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

        self.ignore_files = {
            ".gitignore",
            ".gitattributes",
            ".DS_Store",
            "Thumbs.db",
            "package-lock.json",
            "yarn.lock",
            "pnpm-lock.yaml",
            "poetry.lock",
            "Pipfile.lock",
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

                if should_ignore_file(file_path, self.ignore_files):
                    continue

                if file_path.suffix not in self.supported_extensions:
                    continue

                try:
                    content = file_path.read_text(
                        encoding="utf-8",
                        errors="ignore"
                    )
                    content = content.strip()

                    if not content:
                        continue

                    if len(content) < self.minimum_content_length:
                        continue
                except Exception:
                    continue

                documents.append(
                    Document(
                        page_content=content.strip(),
                        metadata={
                            "file_name": file_path.name,
                            "file_path": str(file_path.relative_to(repository_path)),
                            "extension": file_path.suffix,
                        },
                    )
                )

            return documents