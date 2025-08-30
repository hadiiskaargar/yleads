"""
Centralized logger factory.
"""
import logging
import sys

def get_logger(name: str = "yleads", level: int = logging.INFO) -> logging.Logger:
    """
    Create a configured logger with stream handler.
    """
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger
    logger.setLevel(level)
    handler = logging.StreamHandler(sys.stdout)
    fmt = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    handler.setFormatter(fmt)
    logger.addHandler(handler)
    return logger
