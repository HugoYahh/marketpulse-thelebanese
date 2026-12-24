import pandas as pd
import pytest

from src.analytics.risk import annualized_volatility_pct, max_drawdown_pct, sharpe_ratio


def test_max_drawdown():
    prices = pd.Series([100.0, 120.0, 90.0, 110.0])

    assert max_drawdown_pct(prices) == pytest.approx(-25.0)


def test_constant_returns_have_no_volatility_and_no_sharpe():
    returns = pd.Series([0.01, 0.01, 0.01])

    assert annualized_volatility_pct(returns) == pytest.approx(0.0)
    assert sharpe_ratio(returns) is None


def test_volatility_is_annualised():
    returns = pd.Series([0.01, -0.01, 0.01, -0.01])

    expected = returns.std() * (252**0.5) * 100
    assert annualized_volatility_pct(returns) == pytest.approx(expected)


def test_too_few_returns():
    assert annualized_volatility_pct(pd.Series([0.01])) is None
    assert sharpe_ratio(pd.Series([0.01])) is None


def test_sharpe_ratio_value():
    returns = pd.Series([0.02, 0.0, 0.02, 0.0])

    # Mean 0.01, standard deviation 0.011547: 0.01 * 252 / (0.011547 * sqrt(252))
    assert sharpe_ratio(returns, risk_free_rate=0.0) == pytest.approx(13.75, abs=0.01)
