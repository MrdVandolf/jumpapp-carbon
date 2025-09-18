import aiopg
from psycopg2.errors import OperationalError
from psycopg2.extras import RealDictCursor
from contextlib import asynccontextmanager


__all__ = ["PostgresConnector"]

class PostgresConnector:

    def __init__(self, config):
        self.host = config["DB_HOST"]
        self.port = config["DB_PORT"]
        self.user = config["DB_USER"]
        self.password = config["DB_PASSWORD"]
        self.database = config["DB_NAME"]

        self.pool = None

    @property
    def dsn(self):
        return f"postgres://{self.user}:{self.password}@{self.host}:{self.port}/{self.database}"

    @property
    def base_dsn(self):
        return f"postgres://{self.user}:{self.password}@{self.host}:{self.port}"

    async def create_pool(self):
        try:
            self.pool = await aiopg.create_pool(self.dsn)
        except OperationalError:
            async with aiopg.connect(self.base_dsn) as connection:
                async with connection.cursor() as cursor:
                    await cursor.execute(f"CREATE DATABASE {self.database}")
            self.pool = await aiopg.create_pool(self.dsn)

    @asynccontextmanager
    async def connect(self):
        if not self.pool:
            await self.create_pool()

        async with self.pool.acquire() as connection:
            yield connection

    @asynccontextmanager
    async def get_cursor(self):
        async with self.connect() as connection:
            async with connection.cursor(cursor_factory=RealDictCursor) as cursor:
                yield cursor

    async def execute(self, query, values=None, result=None):
        async with self.get_cursor() as cursor:
            await cursor.execute(query, values)
            if result == "fetchall":
                return await cursor.fetchall()
