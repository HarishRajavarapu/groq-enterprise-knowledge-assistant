
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Groq API configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Model configuration
MODEL_NAME = os.getenv("MODEL_NAME", "openai/gpt-oss-20b")
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "2048"))
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.2"))

# Agent configuration
MAX_TOOL_CALLS = 8

# Project information
PROJECT_NAME = "Groq Enterprise Knowledge Assistant"


def validate_config():
    """Check whether the required configuration is available."""
    if not GROQ_API_KEY:
        raise ValueError(
            "GROQ_API_KEY is missing. Check your .env file."
        )

    return True
