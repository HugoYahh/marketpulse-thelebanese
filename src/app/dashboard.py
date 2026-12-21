"""MarketPulse dashboard."""

from pathlib import Path

import pandas as pd
from dash import Dash, Input, Output, dcc, html

from src.app.charts import METRICS, comparison_figure
from src.app.data_view import price_payload, restore_prices
from src.app.filters import PERIODS, period_snapshot
from src.app.kpis import kpi_cards
from src.config import DATA_SOURCE, INTERVAL, all_assets, all_tickers

ASSETS_DIR = Path(__file__).with_name("assets")


def metadata_items(meta):
    start = meta.get("start", meta.get("start_date", "-"))
    end = meta.get("end", meta.get("end_date", "-"))
    frequency = meta.get("frequency", INTERVAL)
    items = [
        html.Span(f"Period: {str(start)[:10]} to {str(end)[:10]}"),
        html.Span(f"Frequency: {frequency}"),
        html.Span("Units: base 100 / %"),
    ]
    for key, label in [
        ("common_dates", "Common dates"),
        ("dropped_dates", "Dropped dates"),
    ]:
        count = meta.get(key, meta.get(f"n_{key}"))
        if count is not None:
            if not isinstance(count, int):
                count = len(count)
            items.append(html.Span(f"{label}: {count}"))
    return items


def empty_snapshot(message, source="No data"):
    frame = pd.DataFrame(columns=all_tickers())
    return {
        "meta": {"source": source, "frequency": INTERVAL},
        "base100": frame,
        "cumulative": frame,
        "kpis": {},
        "warnings": [message],
    }


def controls():
    return html.Div(
        [
            html.Div(
                [
                    html.Label("Period", htmlFor="period"),
                    dcc.Dropdown(
                        id="period",
                        options=[{"label": p, "value": p} for p in PERIODS],
                        value="1Y",
                        clearable=False,
                    ),
                ]
            ),
            html.Div(
                [
                    html.Label("Metric", htmlFor="metric"),
                    dcc.Dropdown(
                        id="metric",
                        options=[{"label": label, "value": key} for key, label in METRICS.items()],
                        value="base100",
                        clearable=False,
                    ),
                ]
            ),
        ],
        className="controls",
    )


def build_layout(snapshot):
    meta = snapshot["meta"]
    assets = all_assets()

    return html.Main(
        [
            dcc.Store(id="price-data"),
            dcc.Interval(id="refresh", interval=5 * 60 * 1000, n_intervals=0),
            html.Header(
                [
                    html.Div([html.H1("MarketPulse"), html.P("The Lebanese")]),
                    html.Div(meta["source"], id="source", className="source"),
                ]
            ),
            html.Div(
                [
                    html.Div(
                        [
                            html.Small("Benchmark" if i == 0 else "Instrument"),
                            html.H2(asset["name"]),
                            html.P(f"{asset['ticker']} | {asset['currency']}"),
                        ],
                        className="asset-card",
                    )
                    for i, asset in enumerate(assets)
                ],
                className="asset-grid",
            ),
            html.Div(
                metadata_items(meta),
                id="metadata",
                className="metadata",
            ),
            html.Div(
                " ".join(snapshot.get("warnings", [])),
                id="warnings",
                className="warnings",
            ),
            html.Section(
                [
                    html.H2("Performance comparison"),
                    controls(),
                    dcc.Graph(id="comparison-chart", figure=comparison_figure(snapshot)),
                ],
                className="panel",
            ),
            html.Section(
                [
                    html.H2("Key indicators"),
                    html.Div(kpi_cards(snapshot), id="kpi-cards", className="asset-grid"),
                ],
                className="panel",
            ),
        ],
        className="dashboard",
    )


def dashboard_values(snapshot, metric):
    return (
        comparison_figure(snapshot, metric),
        kpi_cards(snapshot),
        snapshot["meta"]["source"],
        metadata_items(snapshot["meta"]),
        " ".join(snapshot.get("warnings", [])),
    )


def render_payload(payload, period, metric, snapshot_builder=None):
    if payload is None:
        return dashboard_values(empty_snapshot("Loading prices..."), metric)
    if "error" in payload:
        return dashboard_values(empty_snapshot(payload["error"]), metric)

    try:
        if snapshot_builder is None:
            from src.analytics.snapshot import build_snapshot

            snapshot_builder = build_snapshot

        prices = restore_prices(payload)
        snapshot = period_snapshot(prices, period, snapshot_builder)
        # The source comes from the actual loader, including the fallback.
        snapshot["meta"]["source"] = payload["source"]
        snapshot["warnings"] = payload["warnings"] + snapshot.get("warnings", [])
        return dashboard_values(snapshot, metric)
    except ImportError:
        message = "Analytics module not available yet"
    except (ValueError, KeyError, TypeError) as error:
        message = f"Cannot display the selected data: {error}"

    return dashboard_values(empty_snapshot(message, payload["source"]), metric)


def create_app(
    price_loader=None, snapshot_builder=None, source=DATA_SOURCE, unavailable_error=ValueError
):
    dash_app = Dash(__name__, title="MarketPulse", assets_folder=str(ASSETS_DIR))
    dash_app.layout = build_layout(empty_snapshot("Loading prices..."))

    @dash_app.callback(Output("price-data", "data"), Input("refresh", "n_intervals"))
    def refresh_prices(n_intervals):
        return price_payload(source, price_loader, unavailable_error)

    @dash_app.callback(
        Output("comparison-chart", "figure"),
        Output("kpi-cards", "children"),
        Output("source", "children"),
        Output("metadata", "children"),
        Output("warnings", "children"),
        Input("price-data", "data"),
        Input("period", "value"),
        Input("metric", "value"),
    )
    def update_dashboard(payload, period, metric):
        return render_payload(payload, period, metric, snapshot_builder)

    return dash_app


app = create_app()


def main():
    app.run(debug=False)


if __name__ == "__main__":
    main()
