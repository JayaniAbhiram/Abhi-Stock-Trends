import yfinance as yf
from typing import Dict, Any

def fetch_stock_price(symbol: str) -> Dict[str, Any]:
    """
    Fetches the current stock price and previous close using yfinance.
    Adds '.NS' for NSE stock ticker formatting.
    """
    ticker_symbol = f"{symbol}.NS"
    try:
        ticker = yf.Ticker(ticker_symbol)
        data = ticker.history(period="2d")
        if data.empty:
            return {"current_price": None, "prev_close": None, "change_pct": None, "predicted_low": None, "predicted_high": None}
            
        # Get the latest available close
        current_price = data['Close'].iloc[-1]
        
        if len(data) > 1:
            prev_close = data['Close'].iloc[-2]
            change_pct = ((current_price - prev_close) / prev_close) * 100
            
            # Calculate classic Support 1 (S1) and Resistance 1 (R1) for today's predicted low and high
            prev_high = data['High'].iloc[-2]
            prev_low = data['Low'].iloc[-2]
            pivot = (prev_high + prev_low + prev_close) / 3
            predicted_low = (pivot * 2) - prev_high
            predicted_high = (pivot * 2) - prev_low
        else:
            prev_close = current_price
            change_pct = 0.0
            # Fallback predicted low of -2% and high of +2% if no previous day data
            predicted_low = current_price * 0.98
            predicted_high = current_price * 1.02
            
        return {
            "current_price": round(current_price, 2),
            "prev_close": round(prev_close, 2),
            "change_pct": round(change_pct, 2),
            "predicted_low": round(predicted_low, 2),
            "predicted_high": round(predicted_high, 2)
        }
    except Exception as e:
        print(f"Error fetching price for {symbol}: {e}")
        return {"current_price": None, "prev_close": None, "change_pct": None, "predicted_low": None, "predicted_high": None}
