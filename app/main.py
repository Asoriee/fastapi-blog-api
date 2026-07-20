from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.logger import log
from app.db.session import engine, Base
from app.api.v1.router import api_router
import time

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description=settings.DESCRIPTION,
)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    log.info(f"Request: {request.method} {request.url.path}")
    response = await call_next(request)
    process_time = time.time() - start_time
    log.info(f"Response: {response.status_code} | Time: {process_time:.3f}s")
    return response


@app.on_event("startup")
async def on_startup():
    log.info("Starting up application...")
    log.info("Database ready (run 'alembic upgrade head' to apply migrations)")


@app.on_event("shutdown")
async def on_shutdown():
    log.info("Shutting down application...")


app.include_router(api_router, prefix="/api/v1")


@app.get("/")
async def root():
    log.debug("Root endpoint called")
    return {
        "message": "Welcome to the FastAPI Blog API. Visit /docs for API documentation."
    }
