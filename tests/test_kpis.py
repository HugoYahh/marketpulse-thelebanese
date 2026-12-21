from src.app.dashboard import demo_snapshot
from src.app.kpis import format_value, kpi_cards
from src.config import all_assets


def test_format_value():
    assert format_value(3.2, "%", signed=True) == "+3.20%"
    assert format_value(-2, " pp", signed=True) == "-2.00 pp"
    assert format_value(None) == "N/A"
    assert format_value(float("nan")) == "N/A"


def test_kpi_cards():
    snapshot = demo_snapshot()
    cards = kpi_cards(snapshot)

    assert len(cards) == len(all_assets())
    for i, (card, asset) in enumerate(zip(cards, all_assets(), strict=True)):
        assert asset["name"] in str(card)
        assert f"+{3 + i}.00%" in str(card)
        if i > 0:
            assert f"+{i}.00 pp" in str(card)


def test_missing_kpi():
    cards = kpi_cards({"kpis": {}})
    assert all("N/A" in str(card) for card in cards)
