import pytest

from src.analytics.returns import cumulative_returns_pct, daily_returns, rebase_100


def test_base_100_starts_at_100(sample_prices):
    rebased = rebase_100(sample_prices)

    assert (rebased.iloc[0] == 100).all()
    assert rebased["FCHI"].iloc[-1] == pytest.approx(103.0)


def test_cumulative_returns(sample_prices):
    cumulative = cumulative_returns_pct(sample_prices)

    assert cumulative.iloc[-1].tolist() == pytest.approx([3.0, 5.0, 5.0])


def test_daily_returns(sample_prices):
    returns = daily_returns(sample_prices)

    assert len(returns) == 4
    assert returns["FCHI"].iloc[0] == pytest.approx(0.01)
    assert returns["MC"].iloc[0] == pytest.approx(-0.01)


def test_zero_first_price_raises(sample_prices):
    sample_prices.iloc[0, 0] = 0.0

    with pytest.raises(ValueError):
        rebase_100(sample_prices)
