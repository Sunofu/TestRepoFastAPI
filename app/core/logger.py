import logging
import sys
from logging import Logger

LOG_FILE = "app_logger.log"

logger: Logger = logging.getLogger("app")
logger.setLevel(logging.DEBUG)

ch = logging.StreamHandler(sys.stdout)
ch.setLevel(logging.INFO)
ch_formatter = logging.Formatter("%(asctime)s %(levelname)s [%(name)s] %(message)s")
ch.setFormatter(ch_formatter)

fh = logging.FileHandler(LOG_FILE, encoding="utf-8")
fh.setLevel(logging.DEBUG)
fh_formatter = logging.Formatter("%(asctime)s %(levelname)s [%(name)s:%(lineno)d] %(message)s")
fh.setFormatter(fh_formatter)

if not logger.handlers:
    logger.addHandler(ch)
    logger.addHandler(fh)
