"""底層：統一 logger，同時輸出到 console 與 logs/test.log"""
import logging
from pathlib import Path

_LOG_DIR = Path(__file__).resolve().parents[1] / "logs"
_FORMAT = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"


def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger
    logger.setLevel(logging.INFO)
    _LOG_DIR.mkdir(exist_ok=True)
    formatter = logging.Formatter(_FORMAT)
    for handler in (logging.StreamHandler(), logging.FileHandler(_LOG_DIR / "test.log", encoding="utf-8")):
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    logger.propagate = False
    return logger
