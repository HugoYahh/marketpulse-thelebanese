from src.app.dashboard import app, build_layout
from src.app.demo import demo_snapshot
from src.config import all_assets


def test_layout_contains_assets():
    layout = str(build_layout(demo_snapshot()))

    for asset in all_assets():
        assert asset["name"] in layout

    assert "SAMPLE (demo)" in layout
    assert "fictitious data" in layout
    assert "Frequency: Daily" in layout
    assert "base 100" in layout


def test_dash_layout_loads():
    response = app.server.test_client().get("/_dash-layout")

    assert response.status_code == 200
    assert b"MarketPulse" in response.data
