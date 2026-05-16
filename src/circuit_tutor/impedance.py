"""Complex impedance helpers for introductory AC circuit analysis."""

from __future__ import annotations

import math


def _as_finite_float(name: str, value: float) -> float:
    """Convert a numeric input to float and reject NaN or infinity."""

    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"{name} must be finite")
    return number


def _nonnegative(name: str, value: float) -> float:
    """Return a finite float after checking that it is not negative."""

    number = _as_finite_float(name, value)
    if number < 0:
        raise ValueError(f"{name} must not be negative")
    return number


def _positive(name: str, value: float) -> float:
    """Return a finite float after checking that it is greater than zero."""

    number = _nonnegative(name, value)
    if number == 0:
        raise ValueError(f"{name} must be greater than zero")
    return number


def _finite_complex(name: str, value: complex) -> complex:
    """Convert to complex and reject NaN or infinity in either component."""

    impedance = complex(value)
    if not math.isfinite(impedance.real) or not math.isfinite(impedance.imag):
        raise ValueError(f"{name} must have finite real and imaginary parts")
    return impedance


def omega(frequency_hz: float) -> float:
    """Return angular frequency in rad/s using ``omega = 2*pi*f``."""

    frequency_hz = _nonnegative("frequency_hz", frequency_hz)
    return 2 * math.pi * frequency_hz


def resistor_impedance(R: float) -> complex:
    """Return ideal resistor impedance: ``Z_R = R``."""

    resistance = _nonnegative("R", R)
    return complex(resistance, 0.0)


def inductor_impedance(L: float, frequency_hz: float) -> complex:
    """Return ideal inductor impedance: ``Z_L = j*omega*L``."""

    inductance = _nonnegative("L", L)
    angular_frequency = omega(frequency_hz)
    return 1j * angular_frequency * inductance


def capacitor_impedance(C: float, frequency_hz: float) -> complex:
    """Return ideal capacitor impedance: ``Z_C = 1/(j*omega*C)``."""

    capacitance = _positive("C", C)
    angular_frequency = omega(_positive("frequency_hz", frequency_hz))
    return 1 / (1j * angular_frequency * capacitance)


def series_impedance(*impedances: complex) -> complex:
    """Return equivalent impedance for impedances connected in series."""

    if not impedances:
        raise ValueError("at least one impedance is required")
    return sum(
        (_finite_complex(f"impedances[{index}]", Z) for index, Z in enumerate(impedances)),
        start=0j,
    )


def parallel_impedance(*impedances: complex) -> complex:
    """Return equivalent impedance for impedances connected in parallel."""

    if not impedances:
        raise ValueError("at least one impedance is required")

    values = tuple(
        _finite_complex(f"impedances[{index}]", Z)
        for index, Z in enumerate(impedances)
    )
    if any(abs(Z) == 0 for Z in values):
        return 0j

    admittance = sum((1 / Z for Z in values), start=0j)
    if abs(admittance) == 0:
        raise ValueError("equivalent impedance is infinite")
    return 1 / admittance


def impedance_polar(Z: complex) -> dict[str, float]:
    """Return impedance magnitude and phase in radians and degrees."""

    impedance = _finite_complex("Z", Z)
    phase_rad = math.atan2(impedance.imag, impedance.real)
    return {
        "magnitude": abs(impedance),
        "phase_rad": phase_rad,
        "phase_deg": math.degrees(phase_rad),
    }


def explain_impedance_component(
    component_type: str,
    value: float,
    frequency_hz: float,
) -> str:
    """Return a student-friendly Markdown derivation for one component."""

    normalized = component_type.strip().lower()
    if normalized in {"resistor", "r"}:
        impedance = resistor_impedance(value)
        title = "Resistor impedance"
        symbol = "R"
        formula = "Z_R = R"
        substitution = f"Z_R = {value} ohm"
    elif normalized in {"inductor", "l"}:
        angular_frequency = omega(frequency_hz)
        impedance = inductor_impedance(value, frequency_hz)
        title = "Inductor impedance"
        symbol = "L"
        formula = "Z_L = j*omega*L"
        substitution = f"Z_L = j*{angular_frequency:.6g}*{value}"
    elif normalized in {"capacitor", "c"}:
        angular_frequency = omega(_positive("frequency_hz", frequency_hz))
        impedance = capacitor_impedance(value, frequency_hz)
        title = "Capacitor impedance"
        symbol = "C"
        formula = "Z_C = 1/(j*omega*C)"
        substitution = f"Z_C = 1/(j*{angular_frequency:.6g}*{value})"
    else:
        raise ValueError("component_type must be resistor, inductor, or capacitor")

    polar = impedance_polar(impedance)
    return "\n".join(
        [
            f"## {title}",
            "",
            f"1. Identify the component value: `{symbol} = {value}`.",
            f"2. Convert frequency to angular frequency: omega = 2*pi*f = {omega(frequency_hz):.6g} rad/s.",
            f"3. Use the impedance formula: `{formula}`.",
            f"4. Substitute values: `{substitution}`.",
            f"5. Result: `Z = {impedance}` ohm.",
            (
                "6. Polar form: "
                f"`|Z| = {polar['magnitude']:.6g}`, "
                f"`phase = {polar['phase_rad']:.6g} rad = {polar['phase_deg']:.6g} deg`."
            ),
        ]
    )


angular_frequency = omega

__all__: list[str] = [
    "angular_frequency",
    "capacitor_impedance",
    "explain_impedance_component",
    "impedance_polar",
    "inductor_impedance",
    "omega",
    "parallel_impedance",
    "resistor_impedance",
    "series_impedance",
]
