import os
from dotenv import load_dotenv

def config_settings():
    load_dotenv()

    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    if OPENAI_API_KEY is None:
        raise RuntimeError("OPENAI_API_KEY is not set. Copy .env.example to .env and add your key.")

    MODEL = os.getenv("TICKETPILOT_MODEL", "gpt-6-luna")                   # text: no conversion
    MAX_CONCURRENCY = int(os.getenv("TICKETPILOT_MAX_CONCURRENCY", "5"))   # "5" → 5
    TIMEOUT_SECONDS = float(os.getenv("TICKETPILOT_TIMEOUT", "30"))        # "30" → 30.0

    return [OPENAI_API_KEY,MODEL,MAX_CONCURRENCY,TIMEOUT_SECONDS]
