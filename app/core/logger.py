import logging
import sys
from pathlib import Path
from loguru import logger
from app.core.config import settings

logger.remove()

LOG_FORMAT = (
    "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
    "<level>{level: <8}</level> | "
    "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | "
    "<level>{message}</level>"
)

logger.add(
    sys.stdout,
    format=LOG_FORMAT,
    level="DEBUG" if settings.DEBUG else "INFO",
    colorize=True,
)

logs_dir = Path("logs")
logs_dir.mkdir(exist_ok=True)

logger.add(
    logs_dir / "app_{time:YYYY-MM-DD}.log",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <0} | {name}:{function}:{line} | {message}",
    level="INFO",
    rotation="1 day",
    retention="7 days",
    compression="zip",
)


class Logger:
    @staticmethod
    def info(message: str, **kwargs):
        logger.info(message, **kwargs)

    @staticmethod
    def debug(message: str, **kwargs):
        logger.debug(message, **kwargs)

    @staticmethod
    def warning(message: str, **kwargs):
        logger.warning(message, **kwargs)

    @staticmethod
    def error(message: str, **kwargs):
        logger.error(message, **kwargs)

    @staticmethod
    def exception(message: str, **kwargs):
        logger.exception(message, **kwargs)


log = Logger()
