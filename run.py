"""
run.py

Main script for AIToExcel.

This script continuously monitors the active cell in Excel. 
When a cell contains a GPT trigger (e.g., "!!!"), it sends the request 
to the GPT model to generate an Excel formula. The formula is then 
inserted into the active cell. The script handles errors gracefully 
and retries according to the configured intervals.
"""

from src.excel_manager import ExcelProcessing
from src.config import POLL_INTERVAL, POLL_INTERVAL_ERROR
from src.utils import logger
import time

if __name__ == "__main__": #Main script for AIToExcel.
    logger.info("Starting Excel automation script...")

    while True:
        try:
            logger.debug("Initializing ExcelProcessing instance...")
            ex = ExcelProcessing()
            logger.info("ExcelProcessing instance created successfully.")

            try:
                logger.debug("Checking and processing the active cell...")
                ex.change_active_cell()
            except Exception as e:
                logger.error(f"Error while processing active cell: {e}", exc_info=True)
                logger.info(f"Retrying in {POLL_INTERVAL_ERROR} seconds...")
                time.sleep(POLL_INTERVAL_ERROR)

            logger.debug(f"Waiting for {POLL_INTERVAL} seconds before next cycle...")
            time.sleep(POLL_INTERVAL)

        except KeyboardInterrupt:
            logger.info("Script stopped by user.")
            break

        except Exception as e:
            logger.critical(f"Unexpected error in main loop: {e}", exc_info=True)
            logger.info(f"Retrying in {POLL_INTERVAL_ERROR} seconds...")
            time.sleep(POLL_INTERVAL_ERROR)
