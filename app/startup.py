import argparse
import fastapi
import uvicorn

from app.config_loader import load_config


def main(env, perform_migrations):
    config = load_config(env)
    app = fastapi.FastAPI()

    uvicorn.run(app, host=config["APP_HOST"], port=config["APP_PORT"])


if __name__ == "__main__":
    argparser = argparse.ArgumentParser()

    argparser.add_argument('--env')
    argparser.add_argument(
        '--perform_migrations',
        action='store_true',
        default=False
    )

    args = argparser.parse_args()

    main(env=args.env, perform_migrations=args.perform_migrations)
