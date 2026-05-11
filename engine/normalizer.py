import json
import os
import re

MAPPING_FILE = os.path.join(os.path.dirname(__file__), "..", "stocks_mapping.json")

def load_mapping():
    if not os.path.exists(MAPPING_FILE):
        return {}
    with open(MAPPING_FILE, "r") as f:
        return json.load(f)

STOCK_MAPPING = load_mapping()

def normalize_stock_input(user_input: str) -> str:
    """
    Takes a string like 'Tata Motors' and returns 'TATAMOTORS'.
    If not found in mapping, assumes the user provided the stock code directly.
    """
    cleaned_input = re.sub(r'[^A-Za-z0-9\s]', '', user_input).strip().upper()
    
    for symbol, aliases in STOCK_MAPPING.items():
        if cleaned_input == symbol.upper() or cleaned_input in [a.upper() for a in aliases]:
            return symbol
            
    # Fallback: assume the user provided the stock code directly
    return cleaned_input.replace(' ', '')
