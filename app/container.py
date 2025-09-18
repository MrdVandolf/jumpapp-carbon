from dependency_injector.containers import DeclarativeContainer
from dependency_injector.providers import Container, Dependency
from app.database.container import PostgresContainer


__all__ = ["AppContainer"]

class AppContainer(DeclarativeContainer):

    config = Dependency()
    postgres = Container(PostgresContainer, config=config)
