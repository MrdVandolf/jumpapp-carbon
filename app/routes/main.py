from fastapi.routing import APIRouter
from fastapi import Request

__all__ = ("router")
router = APIRouter()


@router.get("/", status_code=200)
async def main(request: Request):
    app_container = request.app.app_container
    config = app_container.config()
    templates = app_container.templates()

    app_host = f"http://{config['APP_HOST']}:{config['APP_PORT']}"
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "app_host": app_host,
        }
    )

@router.post("/carbon", status_code=200)
async def get_carbon(request: Request):
    # placeholder
    return {"carbon": 50}
