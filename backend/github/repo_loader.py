from pathlib import Path
from git import Repo
import shutil


class RepositoryLoader:
    """
    Handles cloning GitHub repositories into the local workspace.
    """

    def __init__(self):
        self.repos_dir = Path("../repos")
        self.repos_dir.mkdir(exist_ok=True)

    def get_repo_name(self, repo_url: str) -> str:
        """
        Extract repository name from GitHub URL.
        Example:
        https://github.com/langchain-ai/langchain
        ->
        langchain
        """
        return repo_url.rstrip("/").split("/")[-1]

    def clone_repository(self, repo_url: str) -> Path:
        """
        Clone the repository and return its local path.
        """

        repo_name = self.get_repo_name(repo_url)

        destination = self.repos_dir / repo_name

        if destination.exists():
            print(f"{repo_name} already exists. Removing old copy...")
            shutil.rmtree(destination)

        print(f"Cloning {repo_name}...")

        Repo.clone_from(repo_url, destination)

        print("Repository cloned successfully!")

        return destination