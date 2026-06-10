"""Configuration values loaded from environment variables."""

import os

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    # The app still works if python-dotenv is not installed in a minimal runtime.
    pass


APP_NAME = os.getenv("APP_NAME", "OpsPulse")
PROJECT_DESCRIPTION = "AI Operations Monitoring and Incident Intelligence Platform"
REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")
DEFAULT_RECORD_COUNT = int(os.getenv("DEFAULT_RECORD_COUNT", "100"))
DEFAULT_ANOMALY_RATE = float(os.getenv("DEFAULT_ANOMALY_RATE", "0.08"))
