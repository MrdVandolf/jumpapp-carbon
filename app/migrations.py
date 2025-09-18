__all__ = ["migrate"]


MIGRATIONS = (
    """
    create table if not exists history (
        id serial primary key,
        date timestamp not null,
        index text not null,
        value integer not null
    );
    """,
)

async def migrate(app_container):
    connector = app_container.postgres.connector()
    for i in MIGRATIONS:
        await connector.execute(i)
