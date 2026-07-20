import time
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request

from app.api.v1.router import api_router
from app.core.config import settings
from app.core.logger import log


@asynccontextmanager
async def lifespan(app: FastAPI):
    log.info("Starting up FastAPI Blog API...")
    log.info(f"Environment: {'DEBUG' if settings.DEBUG else 'PRODUCTION'}")
    log.info(f"Database URL: {settings.DATABASE_URL}")
    log.info("Database ready (run 'alembic upgrade head' to apply migrations)")
    yield
    log.info("Shutting down FastAPI Blog API...")


app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description=settings.DESCRIPTION,
    lifespan=lifespan,
)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    log.info(f"Request: {request.method} {request.url.path}")
    response = await call_next(request)
    process_time = time.time() - start_time
    log.info(f"Response: {response.status_code} | Time: {process_time:.3f}s")
    return response


app.include_router(api_router, prefix="/api/v1")


@app.get("/", include_in_schema=False)
async def root():
    return {
        "message": "Welcome to FastAPI Blog API",
        "version": settings.VERSION,
        "documentation": "/docs",
        "health_check": "/api/v1/health",
    }


@app.get("/api/v1/health", tags=["health"])
async def health_check():
    return {
        "status": "healthy",
        "version": settings.VERSION,
    }
