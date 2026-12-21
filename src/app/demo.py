"""Fake snapshot for offline development and tests."""

import pandas as pd

from src.config import all_assets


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


def main():
    """Launch a local preview using fictitious data, not Yahoo."""
    from src.app.dashboard import create_app

    dashboard = create_app(
        price_loader=lambda source: demo_snapshot()["base100"],
        snapshot_builder=lambda prices, **kwargs: demo_snapshot(),
        source="sample",
    )
    dashboard.run(debug=False)


if __name__ == "__main__":
    main()
