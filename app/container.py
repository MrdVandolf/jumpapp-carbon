from dependency_injector.containers import DeclarativeContainer
from dependency_injector.providers import Container, Dependency, Singleton
from fastapi.templating import Jinja2Templates

from app.database.container import PostgresContainer
from app.repository.container import RepositotyContainer


__all__ = ["AppContainer"]

class AppContainer(DeclarativeContainer):

    config = Dependency()
    templates = Singleton(Jinja2Templates, directory="templates")
    postgres = Container(PostgresContainer, config=config)
    repository = Container(RepositotyContainer, postgres=postgres)
