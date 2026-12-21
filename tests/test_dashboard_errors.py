from src.app.dashboard import create_app, render_payload
from src.app.data_view import price_payload, restore_prices
from src.app.demo import demo_snapshot


class DataUnavailable(Exception):
    pass


def test_yahoo_fallback(sample_prices):
    calls = []

    def loader(source):
        calls.append(source)
        if source == "yahoo":
            raise DataUnavailable("Timeout")
        return sample_prices

    payload = price_payload("yahoo", loader, DataUnavailable)
    assert calls == ["yahoo", "sample"]
    assert payload["source"] == "SAMPLE"
    assert "Showing SAMPLE instead" in payload["warnings"][0]

    _, _, source, _, warnings = render_payload(
        payload, "1Y", "base100", lambda prices, **kwargs: demo_snapshot()
    )
    assert source == "SAMPLE"
    assert "Showing SAMPLE instead" in warnings
    assert "fictitious data" in warnings


def test_sample_unavailable():
    def loader(source):
        raise DataUnavailable("File missing")

    payload = price_payload("sample", loader, DataUnavailable)
    assert "File missing" in payload["error"]

    figure, _, source, _, warnings = render_payload(payload, "1Y", "base100")
    assert source == "No data"
    assert "File missing" in warnings
    assert all(len(trace.y) == 0 for trace in figure.data)


def test_live_source(sample_prices):
    payload = price_payload("yahoo", lambda source: sample_prices)
    assert payload["source"] == "LIVE"
    assert restore_prices(payload).index.equals(sample_prices.index)


def test_bloomberg_sample(sample_prices):
    payload = price_payload("bloomberg", lambda source: sample_prices)
    assert payload["source"] == "APPROVED_SAMPLE"


def test_no_fetch_when_creating_app(sample_prices):
    calls = []

    def loader(source):
        calls.append(source)
        return sample_prices

    dashboard = create_app(price_loader=loader, source="sample")
    client = dashboard.server.test_client()
    assert client.get("/_dash-layout").status_code == 200
    assert calls == []

    response = client.post(
        "/_dash-update-component",
        json={
            "output": "price-data.data",
            "outputs": {"id": "price-data", "property": "data"},
            "inputs": [{"id": "refresh", "property": "n_intervals", "value": 0}],
            "state": [],
            "changedPropIds": ["refresh.n_intervals"],
        },
    )
    assert response.status_code == 200
    assert calls == ["sample"]
    assert response.json["response"]["price-data"]["data"]["source"] == "SAMPLE"


def test_analytics_error(sample_prices):
    def builder(prices, start, end):
        raise ValueError("Not enough common dates")

    payload = price_payload("sample", lambda source: sample_prices)
    _, _, source, _, warnings = render_payload(payload, "1M", "base100", builder)
    assert source == "SAMPLE"
    assert "Not enough common dates" in warnings


def test_sample_never_labelled_live(sample_prices):
    sample_prices.attrs["source"] = "LIVE"
    payload = price_payload("sample", lambda source: sample_prices)
    assert payload["source"] == "SAMPLE"


def test_fallback_also_unavailable():
    def loader(source):
        raise DataUnavailable(f"{source} unavailable")

    payload = price_payload("yahoo", loader, DataUnavailable)
    assert "sample unavailable" in payload["error"]
