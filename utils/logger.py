import logging
import os
from datetime import datetime

def get_logger():
    os.makedirs("logs", exist_ok=True)

    logger = logging.getLogger("HCL_Automation")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        file_name = f"logs/test_run_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"

        file_handler = logging.FileHandler(file_name)
        console_handler = logging.StreamHandler()

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
        )

        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger
