from typing import Dict, List, Any

def format_telegram_reply(symbol: str, original_input: str, analysis: Dict[str, Any], news_items: List[Dict]) -> str:
    """
    Formats the analysis result into a clean HTML message suitable for Telegram.
    """
    verdict = analysis.get("verdict", "Uncertain")
    confidence = analysis.get("confidence", "Low")
    reasons = analysis.get("reasons", [])
    action = analysis.get("action", "HOLD")
    news_predicted_low = analysis.get("news_predicted_low")
    news_predicted_high = analysis.get("news_predicted_high")
    phase = analysis.get("phase", "Unknown Phase")
    time_str = analysis.get("checked_time", "Unknown Time")
    
    # Extract price data if available
    price_data = analysis.get("price_data", {})
    curr_price = price_data.get("current_price")
    change_pct = price_data.get("change_pct")
    
    emoji = "📈" if "Bullish" in verdict else "📉" if "Bearish" in verdict else "⚖️"
    
    reply = f"📊 <b>Stock:</b> {original_input.upper()} (NSE: {symbol})\n"
    reply += f"🕒 <b>Market Phase:</b> {phase} ({time_str})\n"
    
    if curr_price is not None:
        sign = "+" if change_pct > 0 else ""
        reply += f"💰 <b>Current Price:</b> ₹{curr_price} ({sign}{change_pct}%)\n"
        
        predicted_low = price_data.get("predicted_low")
        predicted_high = price_data.get("predicted_high")
        if predicted_low is not None and predicted_high is not None:
            reply += f"📉 <b>Expected Lowest Value (Pivot Support):</b> ₹{predicted_low}\n"
            reply += f"📈 <b>Expected Highest Value (Pivot Resistance):</b> ₹{predicted_high}\n"
        
    reply += "\n"
    reply += f"{emoji} <b>Verdict:</b> {verdict}\n"
    reply += f"🎯 <b>Confidence:</b> {confidence}\n"
    reply += f"⚡ <b>Action:</b> {action}\n"
    
    if news_predicted_low and news_predicted_high:
        reply += f"📉 <b>Expected Lowest Value (News Based):</b> ₹{news_predicted_low}\n"
        reply += f"📈 <b>Expected Highest Value (News Based):</b> ₹{news_predicted_high}\n\n"
    else:
        reply += "\n"
    
    reply += "📝 <b>Reasons:</b>\n"
    for r in reasons:
        reply += f"- {r}\n"
        
    reply += "\n📰 <b>Latest Headlines:</b>\n"
    if not news_items:
        reply += "- <i>No news fetched</i>\n"
    else:
        for n in news_items:
            # Clean title for HTML parsing
            title = n['title'].replace("<", "&lt;").replace(">", "&gt;")
            pub_date = n.get('published', 'Unknown time')
            reply += f"- {title}\n  <i>(Published: {pub_date})</i>\n"

    reply += "\n⚠️ <i>Disclaimer: Automated probability estimate based on free news. Not financial advice.</i>"
    return reply

def format_unknown_stock(original_input: str) -> str:
    cleaned = original_input.replace("<", "&lt;").replace(">", "&gt;")
    return f"❌ Stock '<b>{cleaned}</b>' not recognized. Please use standard NSE symbols or full company names."
