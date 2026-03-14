"""OpenAI function-calling schemas and tool registry."""

from collections.abc import Callable

from financial_agent.tools import (
    get_company_info,
    get_earnings,
    get_news,
    get_stock_price,
)

TOOL_DEFINITIONS: list[dict] = [
    {
        "type": "function",
        "function": {
            "name": "get_stock_price",
            "description": "Get stock price and quote for a ticker (e.g. AAPL).",
            "parameters": {
                "type": "object",
                "properties": {
                    "ticker": {
                        "type": "string",
                        "description": "Stock ticker symbol (e.g., AAPL, MSFT)",
                    },
                },
                "required": ["ticker"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_company_info",
            "description": "Get company profile: name, sector, industry, description.",
            "parameters": {
                "type": "object",
                "properties": {
                    "ticker": {
                        "type": "string",
                        "description": "Stock ticker symbol (e.g., AAPL, MSFT)",
                    },
                },
                "required": ["ticker"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_earnings",
            "description": "Get earnings, revenue, net income, EPS for a company.",
            "parameters": {
                "type": "object",
                "properties": {
                    "ticker": {
                        "type": "string",
                        "description": "Stock ticker symbol (e.g., AAPL, MSFT)",
                    },
                },
                "required": ["ticker"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_news",
            "description": "Get recent news headlines for a company.",
            "parameters": {
                "type": "object",
                "properties": {
                    "ticker": {
                        "type": "string",
                        "description": "Stock ticker symbol (e.g., AAPL, MSFT)",
                    },
                },
                "required": ["ticker"],
            },
        },
    },
]

AVAILABLE_TOOLS: dict[str, Callable[..., dict]] = {
    "get_stock_price": get_stock_price,
    "get_company_info": get_company_info,
    "get_earnings": get_earnings,
    "get_news": get_news,
}
