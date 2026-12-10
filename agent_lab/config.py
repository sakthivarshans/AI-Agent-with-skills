"""Settings. Edit here or in the .env file."""
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
SANDBOX_DIR = ROOT / "sandbox"          # file tools can only touch this folder

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
MODEL_NAME = os.getenv("MODEL_NAME", "openai/gpt-4o-mini")

SELECTION_MODE = os.getenv("SELECTION_MODE", "hybrid")   # rule | llm | hybrid
MIN_SCORE = 1        # keyword hits needed for rules to be "confident" (try 2 = stricter)
