import logging
from colorama import init, Fore, Style 
from src.config import DEBUG_LVL, LOG_FLAG

init(autoreset=True)

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

if not logger.handlers: 
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(DEBUG_LVL)

    try:
        file_handler = logging.FileHandler("app.log", encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)
    except IOError as e:
        print(f"Failed to create log file: {e}")
        file_handler = None

    log_format = "%(asctime)s - %(filename)-17s - %(levelname)-6s - %(message)-50s"
    date_format = "%Y-%m-%d %H:%M:%S"

    class ColorFormatter(logging.Formatter):
        """Custom formatter for colored logs based on level"""
        COLORS = {
            logging.DEBUG: Fore.CYAN,
            logging.INFO: Fore.GREEN,
            logging.WARNING: Fore.YELLOW,
            logging.ERROR: Fore.RED,
            logging.CRITICAL: Fore.RED + Style.BRIGHT,
        }

        def format(self, record):
            log_message = super().format(record)
            return self.COLORS.get(record.levelno, "") + log_message

    console_handler.setFormatter(ColorFormatter(log_format, date_format))
    if file_handler:
        file_handler.setFormatter(logging.Formatter(log_format, date_format))

    logger.addHandler(console_handler)
    if file_handler and LOG_FLAG:
        logger.addHandler(file_handler)


# logger.debug("This is a debug message")
# logger.info("This is an info message")
# logger.warning("This is a warning message")
# logger.error("This is an error message")
# logger.critical("This is a critical message")
