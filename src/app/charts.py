"""Comparison chart using the analytics snapshot."""

import plotly.graph_objects as go

from src.config import all_assets

METRICS = {
    "base100": "Base 100",
    "cumulative": "Cumulative return (%)",
}

COLORS = ["#66788a", "#006eae", "#be8040"]


def comparison_figure(snapshot, metric="base100"):
    frame = snapshot[metric]
    figure = go.Figure()

    for i, asset in enumerate(all_assets()):
        ticker = asset["ticker"]
        figure.add_trace(
            go.Scatter(
                x=frame.index,
                y=frame[ticker].tolist(),
                name=asset["name"],
                mode="lines",
                line={"color": COLORS[i % len(COLORS)], "width": 2},
            )
        )

    figure.update_layout(
        template="plotly_white",
        xaxis_title="Date",
        yaxis_title=METRICS[metric],
        hovermode="x unified",
        legend={"orientation": "h", "y": 1.12},
        margin={"l": 55, "r": 20, "t": 45, "b": 45},
        height=400,
    )
    return figure
