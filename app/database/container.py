from dependency_injector.containers import DeclarativeContainer
from dependency_injector.providers import Singleton, Dependency

from app.database.connector import PostgresConnector

__all__ = ["PostgresContainer"]

class PostgresContainer(DeclarativeContainer):

    config = Dependency()
    connector = Singleton(
        PostgresConnector,
        config=config,
    )
