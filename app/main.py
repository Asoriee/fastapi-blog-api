from fastapi import FastAPI
from app.core.config import settings
from app.db.session import init_db

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description=settings.DESCRIPTION,
)


@app.on_event("startup")
async def on_startup():
    init_db()


@app.get("/")
async def root():
    return {
        "message": "Welcome to the FastAPI Blog API. Visit /docs for API documentation."
    }
