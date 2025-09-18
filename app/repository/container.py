from dependency_injector.providers import Factory, Dependency
from dependency_injector.containers import DeclarativeContainer

from app.repository.carbon import CarbonRepository

__all__ = ["RepositotyContainer"]

class RepositotyContainer(DeclarativeContainer):

    postgres = Dependency()
    carbon = Factory(
        CarbonRepository,
        postgres=postgres,
    )
