import os
from pathlib import Path

from dotenv import load_dotenv


# Load variables from the .env file in this project folder.
ENV_PATH = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=ENV_PATH)


GEMINI_API_KEY: str | None = os.getenv("GEMINI_API_KEY")
