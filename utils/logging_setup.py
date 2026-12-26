
import logging
from pathlib import Path


def get_logger():
    folder = Path.home() / "AS_PHONE_MANAGER"
    folder.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("AS_PHONE_MANAGER")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        file_handler = logging.FileHandler(
            folder / "app.log",
            encoding="utf-8"
        )

        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )

        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger
