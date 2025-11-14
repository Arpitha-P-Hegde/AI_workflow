import logging
import os
from logging import FileHandler, StreamHandler

LOG_PATH = os.environ.get("LOG_PATH", "logs/app.log")

os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)

formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

logger = logging.getLogger("ml_project")
logger.setLevel(logging.INFO)

# Avoid duplicate handlers during tests/imports
if not logger.handlers:
    fh = FileHandler(LOG_PATH)
    fh.setFormatter(formatter)
    logger.addHandler(fh)
    sh = StreamHandler()
    sh.setFormatter(formatter)
    logger.addHandler(sh)
