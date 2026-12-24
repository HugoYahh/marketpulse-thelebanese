"""Static page layout. Content is filled by the callbacks in dashboard.py."""

from dash import dcc, html

from src import config

PERIODS = {"1M": 1, "3M": 3, "6M": 6, "1Y": 12}
REFRESH_MINUTES = 15


def build_layout():
    """Header, controls, warning area, chart, KPI cards and refresh timer."""
    instruments = " and ".join(f"{a['name']} ({a['yahoo']})" for a in config.INSTRUMENTS)
    benchmark = f"{config.BENCHMARK['name']} ({config.BENCHMARK['yahoo']})"
    return html.Div(
        [
            html.H1("MarketPulse - The Lebanese"),
            html.P(f"{instruments} compared with the {benchmark} benchmark."),
            html.P(id="data-info", style={"color": "#57606a"}),
            html.Div(
                [
                    html.Label("Period"),
                    dcc.RadioItems(id="period", options=list(PERIODS), value="1Y", inline=True),
                    html.Label("Metric", style={"marginLeft": "24px"}),
                    dcc.RadioItems(
                        id="metric",
                        options=[
                            {"label": "Base 100", "value": "base100"},
                            {"label": "Cumulative return (%)", "value": "cumulative"},
                        ],
                        value="base100",
                        inline=True,
                    ),
                ],
                style={"display": "flex", "gap": "8px", "alignItems": "center", "flexWrap": "wrap"},
            ),
            html.Div(id="warnings", style={"margin": "12px 0"}),
            dcc.Graph(id="comparison-chart"),
            html.Div(id="kpi-cards", style={"display": "flex", "gap": "16px", "flexWrap": "wrap"}),
            dcc.Interval(id="refresh", interval=REFRESH_MINUTES * 60 * 1000),
        ],
        style={
            "fontFamily": "sans-serif",
            "maxWidth": "1100px",
            "margin": "0 auto",
            "padding": "16px",
        },
    )
