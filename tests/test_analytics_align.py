import pandas as pd

from src.analytics.align import align_prices


def test_complete_prices_are_unchanged(sample_prices):
    aligned, dropped = align_prices(sample_prices)

    assert len(aligned) == 5
    assert dropped == []


def test_dates_with_a_missing_series_are_dropped(prices_with_gaps):
    aligned, dropped = align_prices(prices_with_gaps)

    assert list(aligned.index.strftime("%Y-%m-%d")) == ["2026-01-05", "2026-01-07", "2026-01-09"]
    assert dropped == list(pd.to_datetime(["2026-01-06", "2026-01-08"]))
    assert not aligned.isna().any().any()
