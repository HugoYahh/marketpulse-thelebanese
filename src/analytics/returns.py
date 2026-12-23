"""Returns and rebased series, computed column by column."""


def daily_returns(prices):
    """Simple daily returns: price(t) / price(t-1) - 1. The first row is dropped."""
    return prices.pct_change(fill_method=None).iloc[1:]


def rebase_100(prices):
    """Rebase every series to 100 on the first date."""
    if prices.empty:
        raise ValueError("Cannot rebase an empty series.")
    first = prices.iloc[0]
    if (first == 0).any():
        raise ValueError("First price is zero: base 100 is undefined.")
    return prices / first * 100


def cumulative_returns_pct(prices):
    """Cumulative return since the first date, in percent."""
    return rebase_100(prices) - 100
