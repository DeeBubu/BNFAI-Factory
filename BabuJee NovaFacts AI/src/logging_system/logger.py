"""
BNFAI Logging System
"""

from loguru import logger
import sys

# Remove the default logger
logger.remove()

# Display logs in the terminal
logger.add(
    sys.stdout,
    level="INFO",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level:<8} | {message}",
)

# Save logs to a file
logger.add(
    "logs/bnfai.log",
    rotation="1 MB",
    level="INFO",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level:<8} | {message}",
)