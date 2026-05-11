import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from config import POSITIVE_KEYWORDS, NEGATIVE_KEYWORDS
from typing import List, Dict, Any
from datetime import datetime
import pytz

def get_market_phase() -> str:
    """Returns 'Pre-Market', 'Live Market', or 'Post-Market' based on IST time."""
    tz = pytz.timezone('Asia/Kolkata')
    now = datetime.now(tz)
    
    # Simple logic for Indian market hours (9:15 AM to 3:30 PM)
    if now.hour < 9 or (now.hour == 9 and now.minute < 15):
        return "Pre-Market"
    elif now.hour > 15 or (now.hour == 15 and now.minute >= 30):
        return "Post-Market"
    else:
        return "Live Market"

def score_stock(symbol: str, news_items: List[Dict], price_data: Dict[str, Any] = None) -> Dict[str, Any]:
    """
    Evaluates news items and returns a sentiment score, confidence, and reasons.
    """
    phase = get_market_phase()
    checked_time = datetime.now(pytz.timezone('Asia/Kolkata')).strftime("%Y-%m-%d %H:%M IST")

    if not news_items:
        return {
            "verdict": "Uncertain / Mixed",
            "confidence": "Low (0%)",
            "reasons": ["No recent news found."],
            "action": "HOLD / AVOID",
            "news_predicted_low": None,
            "news_predicted_high": None,
            "phase": phase,
            "checked_time": checked_time,
            "price_data": price_data or {}
        }
        
    pos_count = 0
    neg_count = 0
    
    for item in news_items:
        title = item['title'].lower()
        for word in POSITIVE_KEYWORDS:
            if word in title:
                pos_count += 1
        for word in NEGATIVE_KEYWORDS:
            if word in title:
                neg_count += 1
                
    total_signals = pos_count + neg_count
    
    curr_price = price_data.get("current_price") if price_data else None
    
    # Simple logic for action and price prediction
    if total_signals == 0:
        verdict = "Neutral"
        confidence = "Low (Lack of strong sentiment words)"
        reason = "News headlines did not contain strong directional keywords."
        action = "HOLD / AVOID"
        
        news_predicted_low = round(curr_price, 2) if curr_price else None
        news_predicted_high = round(curr_price * 1.005, 2) if curr_price else None
            
    elif pos_count > neg_count:
        verdict = "Bullish Today"
        confidence = f"Medium-High ({min(100, int((pos_count/total_signals)*100))}%)"
        reason = f"Found {pos_count} positive signals vs {neg_count} negative signals in recent news."
        action = "Consider BUY (High Risk, Sentiment Driven)"
        
        news_predicted_low = round(curr_price * 1.01, 2) if curr_price else None
        news_predicted_high = round(curr_price * 1.025, 2) if curr_price else None
            
    elif neg_count > pos_count:
        verdict = "Bearish Today"
        confidence = f"Medium-High ({min(100, int((neg_count/total_signals)*100))}%)"
        reason = f"Found {neg_count} negative signals vs {pos_count} positive signals in recent news."
        action = "Consider SELL / AVOID (High Risk)"
        
        news_predicted_low = round(curr_price * 0.975, 2) if curr_price else None
        news_predicted_high = round(curr_price * 0.99, 2) if curr_price else None
            
    else:
        verdict = "Mixed / Uncertain"
        confidence = "Low (Conflicting signals)"
        reason = "Equal number of positive and negative signals found."
        action = "HOLD / WAIT"
        
        news_predicted_low = round(curr_price * 0.99, 2) if curr_price else None
        news_predicted_high = round(curr_price * 1.01, 2) if curr_price else None
        
    return {
        "verdict": verdict,
        "confidence": confidence,
        "reasons": [reason],
        "action": action,
        "news_predicted_low": news_predicted_low,
        "news_predicted_high": news_predicted_high,
        "phase": phase,
        "checked_time": checked_time,
        "price_data": price_data or {}
    }
