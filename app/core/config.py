import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()


class Settings(BaseSettings):
    PROJECT_NAME: str = "FastAPI Blog API"
    VERSION: str = "0.1.0"
    DESCRIPTION: str = "A simple and modern blog RESTful API."
    DEBUG: bool = os.getenv("DEBUG", "TRUE").lower() == "true"
    SECRET_KEY: str = os.getenv(
        "SECRET_KEY", "Aa9Dp2AQXMb7oh2DWDdV4FCkOU6HDks5BKpBRxFfFEL"
    )
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./blog.db")

    class Config:
        case_sensitive = True


settings = Settings()
