__all__ = ["CarbonRepository"]


class CarbonRepository():

    def __init__(self, postgres):
        self.connector = postgres.connector()

    async def create(self, date, index, value):
        query = "insert into history(date, index, value) values (%s, %s, %s);"
        await self.connector.execute(query, values=(date, index, value))

    async def read(self):
        query = "select * from history;"
        return await self.connector.execute(query, result="fetchall")
