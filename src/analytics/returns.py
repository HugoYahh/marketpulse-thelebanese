"""Returns and rebased series, computed column by column."""


def daily_returns(prices):
    """Simple daily returns: price(t) / price(t-1) - 1. The first row is dropped."""
    return prices.pct_change().iloc[1:]
