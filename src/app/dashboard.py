"""MarketPulse dashboard."""

from pathlib import Path

import pandas as pd
from dash import Dash, dcc, html

from src.app.charts import comparison_figure
from src.app.kpis import kpi_cards
from src.config import all_assets

ASSETS_DIR = Path(__file__).with_name("assets")


def demo_snapshot():
    """Fake values used to develop the dashboard offline."""
    dates = pd.date_range("2026-01-05", periods=5, freq="B")
    base100 = pd.DataFrame(
        {
            asset["ticker"]: [100, 101 + i, 99 + i, 102 + i, 103 + i]
            for i, asset in enumerate(all_assets())
        },
        index=dates,
    )
    return {
        "base100": base100,
        "cumulative": base100 - 100,
        "kpis": {
            asset["ticker"]: {"total_return_pct": 3.0 + i, "excess_vs_benchmark_pts": float(i)}
            for i, asset in enumerate(all_assets())
        },
        "meta": {
            "source": "SAMPLE (demo)",
            "start": "2026-01-05",
            "end": "2026-01-09",
            "frequency": "Daily",
        },
        "warnings": ["Demo only - fictitious data"],
    }


def build_layout(snapshot):
    meta = snapshot["meta"]
    assets = all_assets()

    return html.Main(
        [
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
                [
                    html.Span(f"Period: {meta['start']} to {meta['end']}"),
                    html.Span(f"Frequency: {meta['frequency']}"),
                    html.Span("Units: base 100 / %"),
                ],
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


app = Dash(__name__, title="MarketPulse", assets_folder=str(ASSETS_DIR))
app.layout = build_layout(demo_snapshot())


def main():
    app.run(debug=False)


if __name__ == "__main__":
    main()
