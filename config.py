import os
from dotenv import load_dotenv

load_dotenv()

# --- GoPratle value proposition (used in every pitch) ---
GOPRATLE_PITCH = (
    "We connect event hosts with vetted planners, DJs, and crew to turn "
    "their visions into unforgettable experiences—weddings, corporate events, "
    "or celebrations—without the guesswork."
)

# --- API keys / config (fill in .env locally — NEVER commit real keys) ---
GOOGLE_SHEET_ID = os.getenv("GOOGLE_SHEET_ID", "")
GOOGLE_SHEETS_CREDENTIALS_PATH = os.getenv("GOOGLE_SHEETS_CREDENTIALS_PATH", "credentials.json")
SEARCH_API_KEY = os.getenv("SEARCH_API_KEY", "")        # Serper.dev / Google Custom Search (for live research)
NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY", "")        # NVIDIA NIM API key (for AI-powered pitches)
EMAIL_API_KEY = os.getenv("EMAIL_API_KEY", "")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")

DEMO_MODE = os.getenv("DEMO_MODE", "true").lower() == "true"

# Your details (update)
YOUR_NAME = os.getenv("YOUR_NAME", "Dhanush Shankar Uppala")
YOUR_ROLE = os.getenv("YOUR_ROLE", "AI Workflow & Automation Intern candidate")
