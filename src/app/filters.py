"""Period selection for the dashboard."""

import pandas as pd

PERIODS = {"1M": 1, "3M": 3, "6M": 6, "1Y": 12}


def period_snapshot(prices, period, build_snapshot):
    if prices.empty:
        raise ValueError("No prices available")
    if period not in PERIODS:
        raise ValueError("Invalid period")

    end = prices.index.max()
    start = end - pd.DateOffset(months=PERIODS[period])
    return build_snapshot(prices, start=start, end=end)
