import os

APP_NAME = "FitPilot AI"
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
# Override this in .env if your Groq account uses a different currently available model.
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
DB_PATH = os.getenv("FITPILOT_DB_PATH", "fitpilot.db")
MAX_CHAT_HISTORY = 12
