import yfinance as yf
import pandas as pd

def get_stock_prices(ticker: str, period: str = "1mo", interval: str = "1d") -> str:
    """
    Fetches historical stock prices for a given ticker.
    """
    try:
        stock = yf.Ticker(ticker)
        hist = stock.history(period=period, interval=interval)
        return hist.to_string()
    except Exception as e:
        return f"Error fetching stock prices: {e}"

def get_financials(ticker: str) -> str:
    """
    Fetches financial statements (balance sheet, income statement, cash flow) for a given ticker.
    """
    try:
        stock = yf.Ticker(ticker)
        financials = stock.financials
        return financials.to_string()
    except Exception as e:
        return f"Error fetching financials: {e}"

def get_key_ratios(ticker: str) -> str:
    """
    Fetches key financial ratios (P/E, P/B, etc.) for a given ticker.
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        # Extract relevant keys to avoid too much token usage
        keys = [
            'marketCap', 'enterpriseValue', 'trailingPE', 'forwardPE',
            'pegRatio', 'priceToBook', 'profitMargins', 'shortRatio',
            'beta', 'returnOnEquity', 'freeCashflow'
        ]
        filtered_info = {k: info.get(k, 'N/A') for k in keys}
        return str(filtered_info)
    except Exception as e:
        return f"Error fetching key ratios: {e}"

def get_news(ticker: str) -> str:
    """
    Fetches recent news for a given ticker.
    """
    try:
        stock = yf.Ticker(ticker)
        news = stock.news
        # Format news for better readability
        formatted_news = []
        for item in news[:5]: # Limit to top 5
            formatted_news.append(f"Title: {item['title']}\nLink: {item['link']}\nPublisher: {item['publisher']}\n")
        return "\n".join(formatted_news)
    except Exception as e:
        return f"Error fetching news: {e}"
