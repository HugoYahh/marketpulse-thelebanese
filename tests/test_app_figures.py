import pytest

from src import config
from src.app.figures import comparison_figure


@pytest.fixture
def snapshot(sample_prices):
    """Hand-made snapshot, so these tests do not depend on the analytics code."""
    base100 = sample_prices / sample_prices.iloc[0] * 100
    return {
        "meta": {"start": "2026-01-05", "end": "2026-01-09", "frequency": "daily"},
        "base100": base100,
        "cumulative": base100 - 100,
    }


def test_figure_has_three_series(snapshot):
    figure = comparison_figure(snapshot)

    assert len(figure.data) == len(config.all_assets())
    benchmark = config.BENCHMARK
    assert figure.data[0].name == f"{benchmark['name']} ({benchmark['yahoo']})"
    assert figure.data[0].line.dash == "dot"


def test_metric_changes_the_values(snapshot):
    base = comparison_figure(snapshot, "base100")
    cumulative = comparison_figure(snapshot, "cumulative")

    assert base.data[0].y[0] == 100
    assert cumulative.data[0].y[0] == 0
    assert "Cumulative" in cumulative.layout.title.text
    assert "2026-01-05 to 2026-01-09 (daily)" in cumulative.layout.title.text
