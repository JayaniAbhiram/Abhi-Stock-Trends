import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

from config import TELEGRAM_BOT_TOKEN
from engine.normalizer import normalize_stock_input
from fetchers.news_fetcher import fetch_stock_news
from fetchers.price_fetcher import fetch_stock_price
from engine.scorer import score_stock
from utils.formatter import format_telegram_reply, format_unknown_stock

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = (
        "Welcome to the Indian Stock Analyzer Bot! 📈\n\n"
        "Send me a stock name or symbol (e.g., 'Tata Motors' or 'INFY'), "
        "and I will analyze the latest free public news to give you a sentiment score.\n\n"
        "You can send multiple stocks separated by commas."
    )
    await update.message.reply_text(welcome_text)

async def analyze_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    
    # Split by comma for multiple stocks
    raw_stocks = [s.strip() for s in text.split(",")]
    
    for raw_stock in raw_stocks:
        if not raw_stock:
            continue
            
        # 1. Normalize
        symbol = normalize_stock_input(raw_stock)
        
        if not symbol:
            await update.message.reply_html(format_unknown_stock(raw_stock))
            continue
            
        # Send processing message
        processing_msg = await update.message.reply_text(f"🔍 Analyzing {symbol}...")
        
        # 2. Fetch News & Price
        news_items = fetch_stock_news(symbol)
        price_data = fetch_stock_price(symbol)
        
        # 3. Score
        analysis = score_stock(symbol, news_items, price_data)
        
        # 4. Format
        reply_html = format_telegram_reply(symbol, raw_stock, analysis, news_items)
        
        # Edit the processing message with final result
        await processing_msg.edit_text(text=reply_html, parse_mode='HTML')

def main():
    if not TELEGRAM_BOT_TOKEN or TELEGRAM_BOT_TOKEN == "your_telegram_bot_token_here":
        print("ERROR: TELEGRAM_BOT_TOKEN is missing or not set in .env file.")
        return
        
    app = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, analyze_message))

    print("Bot is polling for messages...")
    app.run_polling()

if __name__ == '__main__':
    main()
