"""Small phasor helpers used by calculations, examples, and the CLI."""

from __future__ import annotations

import math


def to_polar(value: complex) -> tuple[float, float, float]:
    """Return magnitude, phase in radians, and phase in degrees."""

    phasor = complex(value)
    phase_rad = math.atan2(phasor.imag, phasor.real)
    return abs(phasor), phase_rad, math.degrees(phase_rad)


def from_polar(magnitude: float, phase_degrees: float) -> complex:
    """Create a complex phasor from magnitude and phase angle in degrees."""

    if magnitude < 0:
        raise ValueError("magnitude must be nonnegative")
    phase_rad = math.radians(phase_degrees)
    return magnitude * (math.cos(phase_rad) + 1j * math.sin(phase_rad))


def format_number(value: float, precision: int = 6) -> str:
    """Format a float compactly for derivations."""

    if abs(value) < 10 ** (-(precision + 1)):
        value = 0.0
    return f"{value:.{precision}g}"


def format_complex(value: complex, unit: str = "ohm", precision: int = 6) -> str:
    """Format a complex value as an engineering-style rectangular phasor."""

    phasor = complex(value)
    real = 0.0 if abs(phasor.real) < 10 ** (-(precision + 1)) else phasor.real
    imag = 0.0 if abs(phasor.imag) < 10 ** (-(precision + 1)) else phasor.imag

    real_text = format_number(real, precision)
    imag_abs_text = format_number(abs(imag), precision)
    suffix = f" {unit}" if unit else ""

    if imag == 0:
        return f"{real_text}{suffix}"
    if real == 0:
        sign = "-" if imag < 0 else ""
        return f"{sign}j{imag_abs_text}{suffix}"
    sign = "+" if imag >= 0 else "-"
    return f"{real_text} {sign} j{imag_abs_text}{suffix}"


def format_phasor(value: complex, unit: str = "", precision: int = 6) -> str:
    """Format a phasor using magnitude and phase angle."""

    magnitude, _, phase_deg = to_polar(value)
    suffix = f" {unit}" if unit else ""
    return (
        f"{format_number(magnitude, precision)} angle "
        f"{format_number(phase_deg, precision)} deg{suffix}"
    )
