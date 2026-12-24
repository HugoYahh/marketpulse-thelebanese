"""Optional risk indicators, all based on daily returns."""

import math

from src import config


def annualized_volatility_pct(returns, periods_per_year=config.TRADING_DAYS_PER_YEAR):
    """Standard deviation of daily returns, annualised, in percent."""
    if len(returns) < 2:
        return None
    return float(returns.std() * math.sqrt(periods_per_year) * 100)


def max_drawdown_pct(prices):
    """Largest drop from a previous peak, in percent (zero or negative)."""
    drawdown = prices / prices.cummax() - 1
    return float(drawdown.min() * 100)


def sharpe_ratio(
    returns,
    risk_free_rate=config.RISK_FREE_RATE,
    periods_per_year=config.TRADING_DAYS_PER_YEAR,
):
    """Annualised Sharpe ratio. Returns None when it is undefined."""
    if len(returns) < 2:
        return None
    volatility = returns.std() * math.sqrt(periods_per_year)
    if volatility == 0 or math.isnan(volatility):
        return None
    annual_return = returns.mean() * periods_per_year
    return float((annual_return - risk_free_rate) / volatility)
