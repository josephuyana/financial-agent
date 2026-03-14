"""yfinance-based data fetching functions for the financial agent."""

from typing import Any

import yfinance as yf


def get_stock_price(ticker: str) -> dict[str, Any]:
    """
    Fetch the current stock price and related quote data for a given ticker.

    Returns a dict with keys: current_price, previous_close, day_high, day_low,
    volume, currency. On error, returns {"error": str}.
    """
    try:
        stock = yf.Ticker(ticker.upper())
        info = stock.info
        if not info or "regularMarketPrice" not in info:
            return {
                "error": f"No quote data found for ticker {ticker}",
            }
        return {
            "current_price": info.get("regularMarketPrice"),
            "previous_close": info.get("previousClose"),
            "day_high": info.get("dayHigh"),
            "day_low": info.get("dayLow"),
            "volume": info.get("volume"),
            "currency": info.get("currency", "USD"),
        }
    except Exception as e:
        return {"error": str(e)}


def get_company_info(ticker: str) -> dict[str, Any]:
    """
    Fetch company profile information for a given ticker.

    Returns a dict with keys: name, sector, industry, description, website,
    employees, market_cap. On error, returns {"error": str}.
    """
    try:
        stock = yf.Ticker(ticker.upper())
        info = stock.info
        if not info or "symbol" not in info:
            return {
                "error": f"No company info found for ticker {ticker}",
            }
        return {
            "name": info.get("longName") or info.get("shortName"),
            "sector": info.get("sector"),
            "industry": info.get("industry"),
            "description": info.get("longBusinessSummary"),
            "website": info.get("website"),
            "employees": info.get("fullTimeEmployees"),
            "market_cap": info.get("marketCap"),
        }
    except Exception as e:
        return {"error": str(e)}


def get_earnings(ticker: str) -> dict[str, Any]:
    """
    Fetch earnings and financial summary for a given ticker.

    Returns a dict with keys: earnings_dates, revenue, net_income, eps.
    On error, returns {"error": str}.
    """
    try:
        stock = yf.Ticker(ticker.upper())
        info = stock.info
        if not info or "symbol" not in info:
            return {
                "error": f"No earnings data found for ticker {ticker}",
            }
        return {
            "earnings_dates": str(info.get("earningsQuarterly", {})),
            "revenue": info.get("totalRevenue"),
            "net_income": info.get("netIncomeToCommon"),
            "eps": info.get("trailingEps"),
        }
    except Exception as e:
        return {"error": str(e)}


def get_news(ticker: str) -> dict[str, Any]:
    """
    Fetch recent news headlines for a given ticker.

    Returns a dict with keys: headlines (list of dicts with title, link, publisher).
    On error, returns {"error": str}.
    """
    try:
        stock = yf.Ticker(ticker.upper())
        news = stock.news
        if not news:
            return {
                "headlines": [],
                "message": f"No news found for ticker {ticker}",
            }
        headlines = [
            {
                "title": n.get("title", ""),
                "link": n.get("link", ""),
                "publisher": n.get("publisher", ""),
            }
            for n in news[:10]
        ]
        return {"headlines": headlines}
    except Exception as e:
        return {"error": str(e)}
