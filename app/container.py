from dependency_injector.containers import DeclarativeContainer
from dependency_injector.providers import Container, Dependency, Singleton
from fastapi.templating import Jinja2Templates

from app.database.container import PostgresContainer



__all__ = ["AppContainer"]

class AppContainer(DeclarativeContainer):

    config = Dependency()
    postgres = Container(PostgresContainer, config=config)
    templates = Singleton(Jinja2Templates, directory="templates")
