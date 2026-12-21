"""Load prices for the dashboard and keep their source visible."""

from io import StringIO

import pandas as pd

SOURCE_LABELS = {
    "yahoo": "LIVE",
    "sample": "SAMPLE",
    "bloomberg": "APPROVED_SAMPLE",
}


def price_payload(source, loader=None, unavailable_error=ValueError):
    if loader is None:
        try:
            from src.data.loader import DataUnavailableError, load_prices
        except ImportError:
            return {"error": "Data loader not available yet"}
        loader = load_prices
        unavailable_error = DataUnavailableError

    if source not in SOURCE_LABELS:
        return {"error": f"Unknown data source: {source}"}

    warnings = []

    def load(selected):
        prices = loader(selected)
        if prices.empty:
            raise ValueError("No prices available")
        return prices

    try:
        try:
            prices = load(source)
        except (unavailable_error, ValueError) as error:
            if source != "yahoo":
                raise
            warnings.append(f"Yahoo unavailable ({error}). Showing SAMPLE instead.")
            source = "sample"
            prices = load(source)
    except (unavailable_error, ValueError) as error:
        return {"error": f"Data unavailable: {error}"}

    label = SOURCE_LABELS[source]
    reported_source = str(prices.attrs.get("source", "")).upper()
    if source == "yahoo" and reported_source in SOURCE_LABELS.values():
        label = reported_source

    return {
        "prices": prices.to_json(orient="split", date_format="iso"),
        "source": label,
        "warnings": warnings,
    }


def restore_prices(payload):
    prices = pd.read_json(StringIO(payload["prices"]), orient="split").astype(float)
    prices.index = pd.to_datetime(prices.index)
    prices.index.name = "date"
    prices.attrs["source"] = payload["source"]
    return prices
