"""Plotting helpers for series RLC frequency responses."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from .resonance import series_rlc_impedance


def _frequency_grid(f_min: float, f_max: float, num_points: int) -> np.ndarray:
    """Return a validated frequency grid in hertz."""

    if f_min <= 0:
        raise ValueError("f_min must be positive")
    if f_max <= 0:
        raise ValueError("f_max must be positive")
    if f_max < f_min:
        raise ValueError("f_max must be greater than or equal to f_min")
    if num_points < 1:
        raise ValueError("num_points must be at least 1")
    return np.linspace(f_min, f_max, num_points)


def _series_impedances(
    R: float,
    L: float,
    C: float,
    frequencies_hz: np.ndarray,
) -> np.ndarray:
    """Calculate series RLC impedance over a frequency grid."""

    return np.asarray(
        [series_rlc_impedance(R, L, C, frequency) for frequency in frequencies_hz],
        dtype=complex,
    )


def _finish_plot(fig, ax, save_path: str | Path | None):
    """Apply shared plot styling and optional saving."""

    ax.grid(True, which="both", alpha=0.3)
    fig.tight_layout()
    if save_path is not None:
        fig.savefig(save_path, bbox_inches="tight")
    return fig


def plot_series_rlc_impedance_response(
    R: float,
    L: float,
    C: float,
    f_min: float,
    f_max: float,
    num_points: int = 1000,
    save_path: str | Path | None = None,
):
    """Plot series RLC impedance magnitude ``|Z|`` versus frequency."""

    frequencies = _frequency_grid(f_min, f_max, num_points)
    impedances = _series_impedances(R, L, C, frequencies)

    fig, ax = plt.subplots()
    ax.plot(frequencies, np.abs(impedances))
    ax.set_title("Series RLC impedance magnitude response")
    ax.set_xlabel("Frequency (Hz)")
    ax.set_ylabel("|Z| (ohm)")
    return _finish_plot(fig, ax, save_path)


def plot_series_rlc_phase_response(
    R: float,
    L: float,
    C: float,
    f_min: float,
    f_max: float,
    num_points: int = 1000,
    save_path: str | Path | None = None,
):
    """Plot series RLC impedance phase angle versus frequency."""

    frequencies = _frequency_grid(f_min, f_max, num_points)
    impedances = _series_impedances(R, L, C, frequencies)

    fig, ax = plt.subplots()
    ax.plot(frequencies, np.angle(impedances, deg=True))
    ax.set_title("Series RLC impedance phase response")
    ax.set_xlabel("Frequency (Hz)")
    ax.set_ylabel("Phase angle (degrees)")
    return _finish_plot(fig, ax, save_path)


def plot_series_rlc_current_response(
    R: float,
    L: float,
    C: float,
    voltage_rms: float,
    f_min: float,
    f_max: float,
    num_points: int = 1000,
    save_path: str | Path | None = None,
):
    """Plot series RLC current magnitude ``I = V/|Z|`` versus frequency."""

    if voltage_rms < 0:
        raise ValueError("voltage_rms must not be negative")

    frequencies = _frequency_grid(f_min, f_max, num_points)
    impedances = _series_impedances(R, L, C, frequencies)
    magnitudes = np.abs(impedances)
    if np.any(magnitudes == 0):
        raise ValueError("current is infinite where impedance magnitude is zero")
    currents = voltage_rms / magnitudes

    fig, ax = plt.subplots()
    ax.plot(frequencies, currents)
    ax.set_title("Series RLC current magnitude response")
    ax.set_xlabel("Frequency (Hz)")
    ax.set_ylabel("Current magnitude (A RMS)")
    return _finish_plot(fig, ax, save_path)
