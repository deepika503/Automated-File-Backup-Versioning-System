import logging

LOG_FILE = "backup_logs.txt"

def setup_logger():
    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

def log_success(message):
    logging.info(message)

def log_error(message):
    logging.error(message)