import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import feedparser
import urllib.parse
from typing import List, Dict
from email.utils import parsedate_to_datetime
from datetime import datetime, timezone, timedelta
from config import MAX_NEWS_ITEMS

def fetch_stock_news(symbol: str) -> List[Dict]:
    """
    Fetches the latest news for a given NSE stock symbol using Google News RSS.
    Returns a list of dictionaries with 'title', 'link', 'published'.
    """
    query = f"{symbol} NSE stock news"
    encoded_query = urllib.parse.quote(query)
    rss_url = f"https://news.google.com/rss/search?q={encoded_query}&hl=en-IN&gl=IN&ceid=IN:en"
    
    feed = feedparser.parse(rss_url)
    
    news_items = []
    now = datetime.now(timezone.utc)
    
    for entry in feed.entries:
        try:
            pub_date_str = entry.published
            dt = parsedate_to_datetime(pub_date_str)
            
            # Filter news older than 48 hours ("just a day before")
            if (now - dt) <= timedelta(days=2):
                pub_date = dt.strftime("%d %b %Y, %H:%M %Z")
                news_items.append({
                    "title": entry.title,
                    "link": entry.link,
                    "published": pub_date
                })
                
            if len(news_items) >= MAX_NEWS_ITEMS:
                break
        except AttributeError:
            pass
            
    return news_items
