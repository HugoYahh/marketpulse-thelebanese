import pytest

from src.analytics.performance import excess_return_pts, total_return_pct


def test_total_return(sample_prices):
    assert total_return_pct(sample_prices["TTE"]) == pytest.approx(5.0)


def test_excess_return_sign():
    assert excess_return_pts(5.0, 3.0) == pytest.approx(2.0)
    assert excess_return_pts(1.0, 3.0) == pytest.approx(-2.0)


def test_single_price_raises(sample_prices):
    with pytest.raises(ValueError):
        total_return_pct(sample_prices["TTE"].iloc[:1])
