from fastapi import FastAPI

from packages.shared.logger import get_logger
from packages.shared.settings import get_settings

settings = get_settings()
logger = get_logger(__name__)

app = FastAPI(title=settings.app_name)


@app.get("/health")
def health() -> dict[str, str]:
    return {
        "status": "ok",
        "app_name": settings.app_name,
        "environment": settings.app_env,
    }
