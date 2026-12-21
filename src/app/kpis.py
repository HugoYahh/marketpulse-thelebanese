"""KPI cards using the analytics snapshot."""

import math

from dash import html

from src.config import all_assets


def format_value(value, unit="", signed=False):
    if value is None or not math.isfinite(value):
        return "N/A"
    number = f"{value:+.2f}" if signed else f"{value:.2f}"
    return f"{number}{unit}"


def kpi_cards(snapshot):
    cards = []
    for i, asset in enumerate(all_assets()):
        values = snapshot.get("kpis", {}).get(asset["ticker"], {})
        rows = [
            html.Div(
                [
                    html.Span("Total return"),
                    html.Strong(format_value(values.get("total_return_pct"), "%", signed=True)),
                ],
                className="kpi-row",
            )
        ]
        if i != 0:
            rows.append(
                html.Div(
                    [
                        html.Span("Excess vs benchmark"),
                        html.Strong(
                            format_value(values.get("excess_vs_benchmark_pts"), " pp", signed=True)
                        ),
                    ],
                    className="kpi-row",
                )
            )
        for key, label, unit in [
            ("volatility_pct", "Volatility", "%"),
            ("max_drawdown_pct", "Max drawdown", "%"),
            ("sharpe", "Sharpe ratio", ""),
        ]:
            if key in values:
                rows.append(
                    html.Div(
                        [html.Span(label), html.Strong(format_value(values[key], unit))],
                        className="kpi-row",
                    )
                )

        cards.append(html.Div([html.H3(asset["name"]), *rows], className="asset-card"))
    return cards
