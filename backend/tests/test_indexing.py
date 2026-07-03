from services.repository_service import RepositoryService


service = RepositoryService()

service.index_repository(
    "https://github.com/langchain-ai/langchain.git"
)