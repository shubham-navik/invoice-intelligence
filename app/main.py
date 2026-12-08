import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException

from app.core.config import get_settings
from app.core.database import check_database, engine
from app.core.redis import check_redis, redis_client

settings = get_settings()
logging.basicConfig(
    level=logging.DEBUG if settings.debug else logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(_app: FastAPI):
    try:
        await check_database()
        await check_redis()
        logger.info("PostgreSQL and Redis connections are ready")
        yield
    finally:
        await redis_client.aclose()
        await engine.dispose()


app = FastAPI(
    title=settings.app_name,
    description="AI-powered invoice extraction and analysis",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/health")
async def health_check():
    try:
        await check_database()
        await check_redis()
    except Exception as exc:
        logger.exception("A health check dependency failed")
        raise HTTPException(
            status_code=503,
            detail="Application dependencies are unavailable",
        ) from exc

    return {
        "status": "healthy",
        "service": "invoice-intelligence",
        "dependencies": {"postgresql": "healthy", "redis": "healthy"},
    }