from src import config
from src.app.components import format_value, kpi_cards, warning_banner

KPIS = {
    "total_return_pct": 5.0,
    "excess_vs_benchmark_pts": 2.0,
    "volatility_pct": 20.0,
    "max_drawdown_pct": -3.0,
    "sharpe": 1.2,
}


def test_format_value():
    assert format_value(2.5, " %") == "+2.50 %"
    assert format_value(2.5, " %", signed=False) == "2.50 %"
    assert format_value(None, " %") == "n/a"


def test_one_card_per_series():
    snapshot = {"kpis": {asset["ticker"]: KPIS for asset in config.all_assets()}}

    cards = kpi_cards(snapshot)
    assert len(cards) == len(config.all_assets())
    for card, asset in zip(cards, config.all_assets(), strict=True):
        assert asset["name"] in str(card)
        assert "Period return" in str(card)
        assert "+5.00 %" in str(card)
        assert "+2.00 pts" in str(card)


def test_missing_kpi():
    snapshot = {"kpis": {asset["ticker"]: {} for asset in config.all_assets()}}

    assert all("n/a" in str(card) for card in kpi_cards(snapshot))


def test_banner_only_when_needed():
    assert warning_banner([]) is None
    banner = warning_banner(["Missing data", "Stale prices"])
    assert "Missing data" in str(banner)
    assert "Stale prices" in str(banner)
