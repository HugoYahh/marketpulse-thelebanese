"""Alignment of the series on the dates they have in common."""


def align_prices(prices):
    """Keep only the dates where every series has a price.

    Returns the aligned DataFrame and the list of dropped dates.
    """
    complete = prices.notna().all(axis=1)
    dropped = list(prices.index[~complete])
    return prices[complete].copy(), dropped
