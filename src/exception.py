import logging
import sys
import os
from datetime import datetime

# ---------------------------
# Setup logger
# ---------------------------
LOG_DIR = os.path.join(os.getcwd(), "logs")
os.makedirs(LOG_DIR, exist_ok=True)

log_file = os.path.join(LOG_DIR, f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log")

logging.basicConfig(
    filename=log_file,
    format="[%(asctime)s] %(levelname)s - %(message)s",
    level=logging.INFO,
)


# ---------------------------
# Custom Exception
# ---------------------------
def error_message_detail(error: Exception, error_detail: sys):
    _, _, exc_tb = error_detail.exc_info()
    file_name = exc_tb.tb_frame.f_code.co_filename
    return f"Error occurred in script: {file_name} at line number: {exc_tb.tb_lineno} with error message: {str(error)}"


class CustomException(Exception):
    def __init__(self, error: Exception, error_detail: sys):
        # Build detailed message first
        self.error_message = error_message_detail(error, error_detail)
        logging.error(self.error_message)  # Automatically logs the error
        # Pass message to base Exception
        super().__init__(self.error_message)

    def __str__(self):
        return self.error_message

