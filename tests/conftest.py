"""Fixtures shared by all tests. None of them uses the network."""

import pandas as pd
import pytest


@pytest.fixture
def sample_prices():
    """Five complete trading days, in the data"""
    dates = pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08", "2026-01-09"])
    data = {
        "FCHI": [7500.0, 7575.0, 7537.5, 7650.0, 7725.0],
        "TTE": [60.0, 61.2, 60.6, 62.4, 63.0],
        "MC": [700.0, 693.0, 707.0, 714.0, 735.0],
    }
    return pd.DataFrame(data, index=pd.Index(dates, name="date"))


@pytest.fixture
def prices_with_gaps(sample_prices):
    """Same series with gaps: one day without TTE, one day without the index."""
    prices = sample_prices.copy()
    prices.loc["2026-01-06", "TTE"] = float("nan")
    prices.loc["2026-01-08", "FCHI"] = float("nan")
    return prices
