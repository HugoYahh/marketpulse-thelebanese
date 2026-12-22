"""Small Dash components: KPI cards and the warning banner."""

from dash import html

from src import config

CARD_STYLE = {
    "border": "1px solid #d0d7de",
    "borderRadius": "8px",
    "padding": "12px 16px",
    "minWidth": "220px",
    "flex": "1",
}


def format_value(value, unit, signed=True):
    """Format a KPI for display, or 'n/a' when it is missing."""
    if value is None:
        return "n/a"
    return f"{value:+.2f}{unit}" if signed else f"{value:.2f}{unit}"


def kpi_card(asset, kpis):
    """One card per series with its KPIs."""
    rows = [
        ("Period return", format_value(kpis.get("total_return_pct"), " %")),
        (
            f"vs {config.BENCHMARK['name']}",
            format_value(kpis.get("excess_vs_benchmark_pts"), " pts"),
        ),
        ("Volatility (annual)", format_value(kpis.get("volatility_pct"), " %", signed=False)),
        ("Max drawdown", format_value(kpis.get("max_drawdown_pct"), " %")),
        ("Sharpe ratio", format_value(kpis.get("sharpe"), "", signed=False)),
    ]
    return html.Div(
        [
            html.H3(f"{asset['name']} ({asset['yahoo']})", style={"margin": "0 0 8px 0"}),
            html.Table(
                [html.Tr([html.Td(label), html.Td(html.B(value))]) for label, value in rows]
            ),
        ],
        style=CARD_STYLE,
    )


def kpi_cards(snapshot):
    """Benchmark card first, then one card per instrument."""
    return [kpi_card(asset, snapshot["kpis"][asset["ticker"]]) for asset in config.all_assets()]


def warning_banner(messages):
    """Yellow banner listing data warnings, or nothing when there are none."""
    if not messages:
        return None
    return html.Div(
        [html.B("Data warnings"), html.Ul([html.Li(m) for m in messages])],
        style={"background": "#fff8c5", "border": "1px solid #d4a72c", "padding": "8px 16px"},
    )
