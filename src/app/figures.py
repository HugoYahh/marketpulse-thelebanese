"""Plotly figures built from a snapshot. Display only, no financial computation."""

import plotly.graph_objects as go

from src import config

METRICS = {
    "base100": {"label": "Base 100", "axis": "Value (base 100)"},
    "cumulative": {"label": "Cumulative return", "axis": "Cumulative return (%)"},
}


def comparison_figure(snapshot, metric="base100"):
    """Line chart of the benchmark and both instruments for the chosen metric."""
    data = snapshot[metric]
    figure = go.Figure()
    for asset in config.all_assets():
        is_benchmark = asset["ticker"] == config.BENCHMARK["ticker"]
        figure.add_trace(
            go.Scatter(
                x=data.index,
                y=data[asset["ticker"]].tolist(),
                mode="lines",
                name=f"{asset['name']} ({asset['yahoo']})",
                line={
                    "width": 3 if is_benchmark else 2,
                    "dash": "dot" if is_benchmark else "solid",
                },
            )
        )
    meta = snapshot["meta"]
    period = f"{meta['start']} to {meta['end']} ({meta['frequency']})"
    figure.update_layout(
        title=f"{METRICS[metric]['label']} - {period}",
        xaxis_title="Date",
        yaxis_title=METRICS[metric]["axis"],
        hovermode="x unified",
        legend={"orientation": "h", "y": -0.2},
        margin={"l": 40, "r": 20, "t": 60, "b": 40},
    )
    return figure
