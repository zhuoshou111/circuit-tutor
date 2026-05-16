"""Small phasor helpers used by calculations, examples, and the CLI."""

from __future__ import annotations

import math


def _finite_complex(name: str, value: complex) -> complex:
    """Convert to complex and reject NaN or infinity in either component."""

    phasor = complex(value)
    if not math.isfinite(phasor.real) or not math.isfinite(phasor.imag):
        raise ValueError(f"{name} must have finite real and imaginary parts")
    return phasor


def to_polar(value: complex) -> tuple[float, float, float]:
    """Return magnitude, phase in radians, and phase in degrees."""

    phasor = _finite_complex("value", value)
    phase_rad = math.atan2(phasor.imag, phasor.real)
    return abs(phasor), phase_rad, math.degrees(phase_rad)


def from_polar(magnitude: float, phase_degrees: float) -> complex:
    """Create a complex phasor from magnitude and phase angle in degrees."""

    if not math.isfinite(magnitude):
        raise ValueError("magnitude must be finite")
    if not math.isfinite(phase_degrees):
        raise ValueError("phase_degrees must be finite")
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

    phasor = _finite_complex("value", value)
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


def phasor_sum(*values: complex) -> complex:
    """Return the sum of one or more finite phasors."""

    if not values:
        raise ValueError("at least one phasor is required")
    return sum(
        (_finite_complex(f"values[{index}]", value) for index, value in enumerate(values)),
        start=0j,
    )


def phase_difference_degrees(reference: complex, target: complex) -> float:
    """Return target phase minus reference phase, normalized to [-180, 180] degrees."""

    _, _, reference_deg = to_polar(reference)
    _, _, target_deg = to_polar(target)
    difference = target_deg - reference_deg
    return (difference + 180) % 360 - 180


def format_polar(value: complex, unit: str = "", precision: int = 6) -> str:
    """Format a phasor in polar magnitude-angle form."""

    return format_phasor(value, unit=unit, precision=precision)
