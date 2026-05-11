from fetchers.price_fetcher import fetch_stock_price
from fetchers.news_fetcher import fetch_stock_news

print("Price:", fetch_stock_price("TCS"))
news = fetch_stock_news("TCS")
print("News length:", len(news))
if news:
    print("Sample news:", news[0])
