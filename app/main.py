from fastapi import FastAPI
from app.core.config import settings


app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description=settings.DESCRIPTION,
)


@app.get("/")
async def root():
    return {"message": "Welcome to the FastAPI Blog API. Visit /docs for API documentation."}