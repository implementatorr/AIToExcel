"""
config.py

Configuration file for AIToExcel project.

Contains all user-editable settings, including:
- Logging options
- GPT trigger symbol
- Polling intervals
- Error handling behavior
- API key and GPT model selection
"""

from dotenv import load_dotenv
import logging
import os

# Load environment variables from .env file
load_dotenv()

# -----------------------------
# Logging configuration
# -----------------------------

# Logging level for the application.
# Default: logging.INFO
# Options: logging.DEBUG, logging.INFO, logging.WARNING, logging.ERROR, logging.CRITICAL
DEBUG_LVL = logging.WARNING

# Flag to show errors in Excel cells.
# If True: cells with invalid requests or errors will be highlighted (red background, white text)
ERROR_FLAG = True  

# Flag to enable logging to file. Useful for debugging.
LOG_FLAG = False

# -----------------------------
# GPT processing settings
# -----------------------------

# Symbol or string that marks a cell for GPT processing.
# Only cells containing this symbol will be processed.
GPT_TRIGGER = "!!!"  

# Interval in seconds to check the active cell for the GPT trigger.
POLL_INTERVAL = 3  

# Interval in seconds to wait before retrying after an error occurs.
POLL_INTERVAL_ERROR = 3  

# Automatically save the Excel workbook after changes are made by GPT.
# True: workbook is saved after each formula insertion
# False: manual save required
AUTO_SAVE = False  

# OpenAI API key for accessing GPT services.
# Loaded from .env file. Make sure to create a .env with your key:
# GPT_KEY=your_openai_api_key_here
OPENAI_API_KEY = os.getenv("GPT_KEY")  

# GPT model to use for requests.
# Default: "gpt-4.1-mini"
# You can change to another compatible OpenAI model if needed.

# Recommended GPT models for generating Excel formulas:
# gpt-5-mini: $0.25/input, $2.00/output per 1M tokens – fast, cheap, good for text tasks
# gpt-4.1-mini: $0.40/input, $1.60/output per 1M tokens – slightly more expensive, handles instructions well
# gpt-5: $1.25/input, $10.00/output per 1M tokens – expensive, overkill for simple formula generation
# gpt-4.1: $2.00/input, $8.00/output per 1M tokens – expensive, better to use mini
GPT_MODEL = "gpt-4.1-mini"  
