"""Simple Matplotlib circuit diagrams for the Streamlit learning interface."""

from __future__ import annotations

import math

import matplotlib.pyplot as plt
from matplotlib.patches import Circle


WIRE_COLOR = "0.15"
COMPONENT_COLOR = "0.05"
LINE_WIDTH = 2.0


def _new_diagram(title: str):
    fig, ax = plt.subplots(figsize=(7, 3.2))
    ax.set_title(title)
    ax.set_aspect("equal")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis("off")
    return fig, ax


def _wire(ax, *points: tuple[float, float]) -> None:
    xs, ys = zip(*points)
    ax.plot(xs, ys, color=WIRE_COLOR, linewidth=LINE_WIDTH, solid_capstyle="round")


def _label(ax, x: float, y: float, text: str) -> None:
    ax.text(x, y, text, ha="center", va="center", fontsize=13, color=COMPONENT_COLOR)


def _source(ax, x: float, y: float) -> None:
    ax.add_patch(Circle((x, y), 0.45, fill=False, linewidth=LINE_WIDTH, color=WIRE_COLOR))
    _label(ax, x, y, "U~")


def _resistor_horizontal(ax, x0: float, x1: float, y: float) -> None:
    step = (x1 - x0) / 8
    points = [(x0, y)]
    for index in range(1, 8):
        x = x0 + index * step
        offset = 0.25 if index % 2 else -0.25
        points.append((x, y + offset))
    points.append((x1, y))
    _wire(ax, *points)


def _resistor_vertical(ax, x: float, y0: float, y1: float) -> None:
    step = (y1 - y0) / 8
    points = [(x, y0)]
    for index in range(1, 8):
        y = y0 + index * step
        offset = 0.25 if index % 2 else -0.25
        points.append((x + offset, y))
    points.append((x, y1))
    _wire(ax, *points)


def _inductor_horizontal(ax, x0: float, x1: float, y: float) -> None:
    samples = 120
    xs = [x0 + (x1 - x0) * index / (samples - 1) for index in range(samples)]
    ys = [
        y + 0.28 * math.sin(2 * math.pi * 3 * index / (samples - 1))
        for index in range(samples)
    ]
    ax.plot(xs, ys, color=COMPONENT_COLOR, linewidth=LINE_WIDTH)


def _inductor_vertical(ax, x: float, y0: float, y1: float) -> None:
    samples = 120
    ys = [y0 + (y1 - y0) * index / (samples - 1) for index in range(samples)]
    xs = [
        x + 0.28 * math.sin(2 * math.pi * 3 * index / (samples - 1))
        for index in range(samples)
    ]
    ax.plot(xs, ys, color=COMPONENT_COLOR, linewidth=LINE_WIDTH)


def _capacitor_horizontal(ax, x0: float, x1: float, y: float) -> None:
    plate_left = (x0 + x1) / 2 - 0.18
    plate_right = (x0 + x1) / 2 + 0.18
    _wire(ax, (x0, y), (plate_left, y))
    _wire(ax, (plate_right, y), (x1, y))
    _wire(ax, (plate_left, y - 0.45), (plate_left, y + 0.45))
    _wire(ax, (plate_right, y - 0.45), (plate_right, y + 0.45))


def _capacitor_vertical(ax, x: float, y0: float, y1: float) -> None:
    plate_low = (y0 + y1) / 2 - 0.18
    plate_high = (y0 + y1) / 2 + 0.18
    _wire(ax, (x, y0), (x, plate_low))
    _wire(ax, (x, plate_high), (x, y1))
    _wire(ax, (x - 0.45, plate_low), (x + 0.45, plate_low))
    _wire(ax, (x - 0.45, plate_high), (x + 0.45, plate_high))


def plot_series_rlc_circuit_diagram():
    """Return a simple series RLC circuit diagram as a Matplotlib figure."""

    fig, ax = _new_diagram("Series RLC Circuit")
    _source(ax, 1.1, 3.0)
    _wire(ax, (1.1, 3.45), (1.1, 4.5), (2.0, 4.5))
    _resistor_horizontal(ax, 2.0, 3.4, 4.5)
    _wire(ax, (3.4, 4.5), (3.9, 4.5))
    _inductor_horizontal(ax, 3.9, 5.4, 4.5)
    _wire(ax, (5.4, 4.5), (5.9, 4.5))
    _capacitor_horizontal(ax, 5.9, 7.1, 4.5)
    _wire(ax, (7.1, 4.5), (8.5, 4.5), (8.5, 1.5), (1.1, 1.5), (1.1, 2.55))
    _label(ax, 2.7, 5.15, "R")
    _label(ax, 4.65, 5.15, "L")
    _label(ax, 6.5, 5.15, "C")
    return fig


def plot_parallel_rlc_circuit_diagram():
    """Return a simple parallel RLC circuit diagram as a Matplotlib figure."""

    fig, ax = _new_diagram("Parallel RLC Circuit")
    _source(ax, 1.1, 3.0)
    _wire(ax, (1.1, 3.45), (1.1, 5.0), (8.6, 5.0))
    _wire(ax, (1.1, 2.55), (1.1, 1.0), (8.6, 1.0))

    _wire(ax, (3.0, 5.0), (3.0, 4.3))
    _resistor_vertical(ax, 3.0, 1.7, 4.3)
    _wire(ax, (3.0, 1.7), (3.0, 1.0))

    _wire(ax, (5.3, 5.0), (5.3, 4.3))
    _inductor_vertical(ax, 5.3, 1.7, 4.3)
    _wire(ax, (5.3, 1.7), (5.3, 1.0))

    _wire(ax, (7.4, 5.0), (7.4, 4.3))
    _capacitor_vertical(ax, 7.4, 1.7, 4.3)
    _wire(ax, (7.4, 1.7), (7.4, 1.0))

    _label(ax, 2.45, 3.0, "R")
    _label(ax, 4.75, 3.0, "L")
    _label(ax, 8.0, 3.0, "C")
    return fig


def plot_component_circuit_diagram(component_type: str):
    """Return a simple source-plus-component circuit diagram."""

    normalized = component_type.strip().lower()
    labels = {
        "电阻": "R",
        "resistor": "R",
        "r": "R",
        "电感": "L",
        "inductor": "L",
        "l": "L",
        "电容": "C",
        "capacitor": "C",
        "c": "C",
    }
    if normalized not in labels:
        raise ValueError("component_type must be resistor, inductor, or capacitor")

    label = labels[normalized]
    fig, ax = _new_diagram(f"Component Circuit: {label}")
    _source(ax, 1.1, 3.0)
    _wire(ax, (1.1, 3.45), (1.1, 4.5), (3.0, 4.5))
    if label == "R":
        _resistor_horizontal(ax, 3.0, 5.2, 4.5)
    elif label == "L":
        _inductor_horizontal(ax, 3.0, 5.2, 4.5)
    else:
        _capacitor_horizontal(ax, 3.0, 5.2, 4.5)
    _wire(ax, (5.2, 4.5), (7.0, 4.5), (7.0, 1.5), (1.1, 1.5), (1.1, 2.55))
    _label(ax, 4.1, 5.15, label)
    return fig


__all__ = [
    "plot_component_circuit_diagram",
    "plot_parallel_rlc_circuit_diagram",
    "plot_series_rlc_circuit_diagram",
]
