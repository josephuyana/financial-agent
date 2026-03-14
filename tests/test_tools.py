"""Basic unit tests for financial agent tools."""

import pytest

from financial_agent.tools import (
    get_company_info,
    get_stock_price,
)


def test_get_stock_price_aapl_returns_current_price() -> None:
    """Test get_stock_price('AAPL') returns a dict with key 'current_price'."""
    result = get_stock_price("AAPL")
    assert isinstance(result, dict)
    if "error" in result:
        pytest.skip("yfinance API unavailable or rate-limited")
    assert "current_price" in result
    assert result["current_price"] is not None


def test_get_company_info_msft_returns_name() -> None:
    """Test get_company_info('MSFT') returns a dict with key 'name'."""
    result = get_company_info("MSFT")
    assert isinstance(result, dict)
    if "error" in result:
        pytest.skip("yfinance API unavailable or rate-limited")
    assert "name" in result
    assert result["name"] is not None


def test_bad_ticker_returns_error() -> None:
    """Test that a bad ticker returns a dict with key 'error'."""
    result = get_stock_price("INVALID_TICKER_XYZ_12345")
    assert isinstance(result, dict)
    assert "error" in result or "current_price" not in result
    if "error" in result:
        assert isinstance(result["error"], str)
