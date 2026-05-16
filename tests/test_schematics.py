import matplotlib

matplotlib.use("Agg")

import pytest
from matplotlib.figure import Figure

from circuit_tutor.schematics import (
    plot_component_circuit_diagram,
    plot_parallel_rlc_circuit_diagram,
    plot_series_rlc_circuit_diagram,
)


def _figure_labels(fig):
    return {text.get_text() for text in fig.axes[0].texts}


def test_series_rlc_circuit_diagram_returns_labeled_figure():
    fig = plot_series_rlc_circuit_diagram()

    assert isinstance(fig, Figure)
    assert fig.axes[0].get_title() == "Series RLC Circuit"
    assert {"R", "L", "C", "U~"}.issubset(_figure_labels(fig))


def test_parallel_rlc_circuit_diagram_returns_labeled_figure():
    fig = plot_parallel_rlc_circuit_diagram()

    assert isinstance(fig, Figure)
    assert fig.axes[0].get_title() == "Parallel RLC Circuit"
    assert {"R", "L", "C", "U~"}.issubset(_figure_labels(fig))


@pytest.mark.parametrize(
    ("component_type", "expected_label"),
    [
        ("电阻", "R"),
        ("电感", "L"),
        ("电容", "C"),
    ],
)
def test_component_circuit_diagram_matches_selected_component(
    component_type,
    expected_label,
):
    fig = plot_component_circuit_diagram(component_type)

    assert isinstance(fig, Figure)
    assert expected_label in _figure_labels(fig)


def test_component_circuit_diagram_rejects_unknown_component():
    with pytest.raises(ValueError):
        plot_component_circuit_diagram("未知元件")
