import logging
import sys

def setup_logging(log_file="trading_bot.log"):
    """
    Sets up logging to both a file (DEBUG level) and console (INFO level).
    """
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.DEBUG)

    # Avoid adding handlers multiple times if setup_logging is called again
    if not logger.handlers:
        # File handler for detailed logs
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.DEBUG)
        file_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        file_handler.setFormatter(file_formatter)

        # We will use 'rich' for most CLI output, so we won't clutter stdout with standard logs 
        # unless it's a critical error not handled by the CLI, but we'll add a minimal console handler just in case.
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.WARNING)
        console_formatter = logging.Formatter('%(levelname)s: %(message)s')
        console_handler.setFormatter(console_formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger

# Global logger instance
logger = setup_logging()
