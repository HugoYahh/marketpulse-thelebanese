from src.app.layout import build_layout


def collect_components(component):
    """Walk the layout tree and collect components by id."""
    components = {}
    if getattr(component, "id", None):
        components[component.id] = component
    children = getattr(component, "children", None)
    if isinstance(children, list):
        for child in children:
            components.update(collect_components(child))
    elif children is not None and hasattr(children, "children"):
        components.update(collect_components(children))
    return components


def test_layout_has_every_component_used_by_callbacks():
    components = collect_components(build_layout())

    expected = {"period", "metric", "data-info", "warnings", "comparison-chart", "kpi-cards"}
    assert expected <= components.keys()
    assert "refresh" in components


def test_controls_and_refresh():
    components = collect_components(build_layout())

    assert components["period"].options == ["1M", "3M", "6M", "1Y"]
    assert components["period"].value == "1Y"
    assert [option["value"] for option in components["metric"].options] == [
        "base100",
        "cumulative",
    ]
    assert components["metric"].value == "base100"
    assert components["refresh"].interval == 15 * 60 * 1000
