import aiohttp
from fastapi.routing import APIRouter
from fastapi import Request


__all__ = ("router")
router = APIRouter()


@router.get("/", status_code=200)
async def main(request: Request):
    app_container = request.app.app_container
    config = app_container.config()
    templates = app_container.templates()
    carbon_repo = app_container.repository.carbon()

    lookups = sorted(await carbon_repo.read(), key=lambda k: -k["id"])
    for i in lookups:
        i["date"] = i["date"].strftime("%m-%d-%Y")
    app_host = f"http://{config['APP_HOST']}:{config['APP_PORT']}"
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "app_host": app_host,
            "history": [] if len(lookups) == 1 else lookups[1:],
            "last_lookup": {} if not lookups else lookups[0],
        }
    )

@router.post("/carbon", status_code=200)
async def get_carbon(request: Request):
    carbon_repo = request.app.app_container.repository.carbon()

    data = await request.json()
    date = data["date"]

    url = f"https://api.carbonintensity.org.uk/intensity/{date}"
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            index = await response.json()

    indexation = {
        "very low": 10,
        "low": 25,
        "moderate": 50,
        "high": 75,
        "very high": 100,
    }
    if not index.get('data'):
        index = "no data"
        value = 0
    else:
        index = index['data'][0]['intensity']['index']
        value = indexation[index]

    await carbon_repo.create(date, index, value)
