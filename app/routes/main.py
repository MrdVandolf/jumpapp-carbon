from fastapi.routing import APIRouter
from fastapi import Request

__all__ = ("router")
router = APIRouter()


@router.get("/", status_code=200)
async def main(request: Request):
    app_container = request.app.app_container
    templates = app_container.templates()
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
        }
    )

