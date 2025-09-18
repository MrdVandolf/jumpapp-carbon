import argparse
import fastapi
import sys
import asyncio
import uvicorn
from starlette.staticfiles import StaticFiles

from app.config_loader import load_config
from app.container import AppContainer
from app.migrations import migrate
from app.routes import __routes__


def setup():
    # aiopg windows workaround
    if sys.version_info >= (3, 8) and sys.platform.lower().startswith("win"):
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

def init_container(config):
    app_container = AppContainer(config=config)
    app_container.wire()
    return app_container


def main(env, perform_migrations):
    setup()
    config = load_config(env)
    app_container = init_container(config)
    app = fastapi.FastAPI()
    app.app_container = app_container
    app.mount("/static", StaticFiles(directory="static"), name="static")
    for router in __routes__:
        app.include_router(router)

    if perform_migrations:
        loop = asyncio.get_event_loop()
        reserve_container = init_container(config)
        loop.run_until_complete(migrate(reserve_container))

    uvicorn.run(app, host=config["APP_HOST"], port=config["APP_PORT"])


if __name__ == "__main__":
    argparser = argparse.ArgumentParser()

    argparser.add_argument('--env')
    argparser.add_argument(
        '--perform-migrations',
        action='store_true',
        default=False
    )

    args = argparser.parse_args()

    main(env=args.env, perform_migrations=args.perform_migrations)
