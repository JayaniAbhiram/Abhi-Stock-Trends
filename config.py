import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

# Positive and negative keywords for scoring
POSITIVE_KEYWORDS = [
    "profit", "surge", "jump", "high", "dividend", "buy", "upgrade", 
    "growth", "record", "soars", "up", "gains", "boost", "beats", "positive"
]

NEGATIVE_KEYWORDS = [
    "loss", "plunge", "fall", "low", "sell", "downgrade", "debt", 
    "scam", "probe", "down", "drops", "crash", "misses", "warning", "negative"
]

# We will fetch up to this many news items per stock
MAX_NEWS_ITEMS = 5
