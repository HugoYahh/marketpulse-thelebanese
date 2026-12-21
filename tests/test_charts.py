import pytest

from src.app.charts import comparison_figure
from src.app.dashboard import demo_snapshot
from src.config import all_assets


@pytest.mark.parametrize("metric", ["base100", "cumulative"])
def test_comparison_chart(metric):
    snapshot = demo_snapshot()
    figure = comparison_figure(snapshot, metric)

    assert len(figure.data) == len(all_assets())
    for trace, asset in zip(figure.data, all_assets(), strict=True):
        assert trace.name == asset["name"]
        assert list(trace.y) == snapshot[metric][asset["ticker"]].tolist()
        assert list(trace.x) == list(snapshot[metric].index)
