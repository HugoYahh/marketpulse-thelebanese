import pandas as pd
import pytest

from src.app.dashboard import create_app, dashboard_values
from src.app.data_view import price_payload
from src.app.demo import demo_snapshot
from src.app.filters import period_snapshot


@pytest.mark.parametrize("period, months", [("1M", 1), ("3M", 3), ("6M", 6), ("1Y", 12)])
def test_period_filter(sample_prices, period, months):
    def builder(prices, start, end):
        assert prices is sample_prices
        assert end == prices.index.max()
        assert start == end - pd.DateOffset(months=months)
        return {"ok": True}

    assert period_snapshot(sample_prices, period, builder) == {"ok": True}


def test_metric_filter():
    snapshot = demo_snapshot()
    figure, *_ = dashboard_values(snapshot, "cumulative")
    assert figure.layout.yaxis.title.text == "Cumulative return (%)"


def test_invalid_period(sample_prices):
    with pytest.raises(ValueError, match="Invalid period"):
        period_snapshot(sample_prices, "2M", lambda *args, **kwargs: {})


def test_callbacks_registered():
    dashboard = create_app()
    response = dashboard.server.test_client().get("/_dash-dependencies")
    assert response.status_code == 200
    assert b'"period"' in response.data
    assert b'"metric"' in response.data


def test_filter_callback(sample_prices):
    calls = []

    def builder(prices, start, end):
        calls.append((prices, start, end))
        return demo_snapshot()

    dashboard = create_app(lambda source: sample_prices, builder)
    key = next(key for key in dashboard.callback_map if "comparison-chart" in key)
    payload = price_payload("sample", lambda source: sample_prices)
    response = dashboard.server.test_client().post(
        "/_dash-update-component",
        json={
            "output": key,
            "outputs": [
                {"id": "comparison-chart", "property": "figure"},
                {"id": "kpi-cards", "property": "children"},
                {"id": "source", "property": "children"},
                {"id": "metadata", "property": "children"},
                {"id": "warnings", "property": "children"},
            ],
            "inputs": [
                {"id": "price-data", "property": "data", "value": payload},
                {"id": "period", "property": "value", "value": "3M"},
                {"id": "metric", "property": "value", "value": "cumulative"},
            ],
            "state": [],
            "changedPropIds": ["period.value"],
        },
    )

    assert response.status_code == 200
    assert len(calls) == 1
    pd.testing.assert_frame_equal(calls[0][0], sample_prices, check_freq=False)
    assert calls[0][1] == sample_prices.index.max() - pd.DateOffset(months=3)
    assert b"Cumulative return (%)" in response.data
