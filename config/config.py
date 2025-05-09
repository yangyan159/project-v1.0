
import os
import logging

# config.config.py
BASE_URL = "https://api-uat.mos.csvw.com"
DEFAULT_HEADERS = {"Content-Type": "application/json"}
TIMEOUT = 10
RETRY_STRATEGY = {"max_retries": 3, "backoff_factor": 0.3}


class Config:
    # Base URL for the API or service
    BASE_URL = os.getenv("BASE_URL", "https://api-uat.mos.csvw.com")

    # Default headers for HTTP requests
    DEFAULT_HEADERS = {
        "Content-Type": "application/json",
        "User-Agent": "MyApp/1.0"
    }

    # Timeout for HTTP requests in seconds
    TIMEOUT = int(os.getenv("TIMEOUT", 10))

    # Retry strategy configuration
    RETRY_STRATEGY = {
        "max_retries": int(os.getenv("MAX_RETRIES", 3)),
        "backoff_factor": float(os.getenv("BACKOFF_FACTOR", 0.3)),
        "status_forcelist": [500, 502, 503, 504]  # This can be left as is or also loaded from env if needed
    }

def get_config():
    logging.basicConfig(level=logging.INFO)
    logging.info("Loading configuration...")
    return {
        "BASE_URL": Config.BASE_URL,
        "DEFAULT_HEADERS": Config.DEFAULT_HEADERS,
        "TIMEOUT": Config.TIMEOUT,
        "RETRY_STRATEGY": Config.RETRY_STRATEGY
    }

# Example usage
if __name__ == "__main__":
    config = get_config()
    print(config)