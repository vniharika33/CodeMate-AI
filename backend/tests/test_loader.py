from github.repo_loader import RepositoryLoader

loader = RepositoryLoader()

repo_path = loader.clone_repository(
    "https://github.com/langchain-ai/langchain"
)

print(repo_path)