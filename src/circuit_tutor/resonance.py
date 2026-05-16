"""RLC resonance formulas for undergraduate circuit analysis."""

from __future__ import annotations

import math

from .impedance import omega


def _finite_float(name: str, value: float) -> float:
    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"{name} must be finite")
    return number


def _nonnegative(name: str, value: float) -> float:
    number = _finite_float(name, value)
    if number < 0:
        raise ValueError(f"{name} must not be negative")
    return number


def _positive(name: str, value: float) -> float:
    number = _finite_float(name, value)
    if number <= 0:
        raise ValueError(f"{name} must be positive")
    return number


def series_rlc_impedance(R: float, L: float, C: float, frequency_hz: float) -> complex:
    """Return series RLC impedance: ``Z = R + j(omega*L - 1/(omega*C))``."""

    resistance = _nonnegative("R", R)
    inductance = _positive("L", L)
    capacitance = _positive("C", C)
    angular_frequency = omega(_positive("frequency_hz", frequency_hz))

    # The imaginary part is net reactance: inductive reactance minus capacitive reactance.
    reactance = angular_frequency * inductance - 1 / (angular_frequency * capacitance)
    return complex(resistance, reactance)


def series_resonance_frequency(L: float, C: float) -> float:
    """Return series RLC resonance frequency: ``f0 = 1/(2*pi*sqrt(L*C))``."""

    inductance = _positive("L", L)
    capacitance = _positive("C", C)
    return 1 / (2 * math.pi * math.sqrt(inductance * capacitance))


def series_quality_factor(R: float, L: float, C: float) -> float:
    """Return series RLC quality factor: ``Q = omega0*L/R``."""

    resistance = _positive("R", R)
    inductance = _positive("L", L)
    capacitance = _positive("C", C)
    omega_0 = 1 / math.sqrt(inductance * capacitance)
    return omega_0 * inductance / resistance


def series_bandwidth(R: float, L: float) -> float:
    """Return series RLC bandwidth in Hz: ``Delta f = R/(2*pi*L)``.

    The angular bandwidth is ``Delta omega = R/L`` rad/s.
    """

    resistance = _positive("R", R)
    inductance = _positive("L", L)
    return resistance / (2 * math.pi * inductance)


def parallel_quality_factor(R: float, L: float, C: float) -> float:
    """Return ideal parallel RLC quality factor: ``Q = R/(omega0*L)``."""

    resistance = _positive("R", R)
    inductance = _positive("L", L)
    capacitance = _positive("C", C)
    omega_0 = 1 / math.sqrt(inductance * capacitance)
    return resistance / (omega_0 * inductance)


def parallel_bandwidth(R: float, C: float) -> float:
    """Return ideal parallel RLC bandwidth in Hz: ``Delta f = 1/(2*pi*R*C)``."""

    resistance = _positive("R", R)
    capacitance = _positive("C", C)
    return 1 / (2 * math.pi * resistance * capacitance)


def series_half_power_frequencies(R: float, L: float, C: float) -> tuple[float, float]:
    """Return ideal series RLC half-power frequencies in hertz.

    These are the frequencies where current magnitude is ``1/sqrt(2)`` of
    the resonant current for a fixed sinusoidal source voltage.
    """

    resistance = _positive("R", R)
    inductance = _positive("L", L)
    capacitance = _positive("C", C)
    discriminant = math.sqrt(resistance**2 + 4 * inductance / capacitance)
    lower_omega = (-resistance + discriminant) / (2 * inductance)
    upper_omega = (resistance + discriminant) / (2 * inductance)
    return lower_omega / (2 * math.pi), upper_omega / (2 * math.pi)


def parallel_half_power_frequencies(R: float, L: float, C: float) -> tuple[float, float]:
    """Return ideal parallel RLC half-power frequencies in hertz.

    These are the frequencies where equivalent impedance magnitude is
    ``1/sqrt(2)`` of its resonant value for a fixed sinusoidal source current.
    """

    resistance = _positive("R", R)
    inductance = _positive("L", L)
    capacitance = _positive("C", C)
    conductance = 1 / resistance
    discriminant = math.sqrt(conductance**2 + 4 * capacitance / inductance)
    lower_omega = (-conductance + discriminant) / (2 * capacitance)
    upper_omega = (conductance + discriminant) / (2 * capacitance)
    return lower_omega / (2 * math.pi), upper_omega / (2 * math.pi)


def explain_series_resonance(R: float, L: float, C: float) -> str:
    """Return a Markdown derivation and interpretation of series RLC resonance."""

    resistance = _positive("R", R)
    inductance = _positive("L", L)
    capacitance = _positive("C", C)
    f_0 = series_resonance_frequency(inductance, capacitance)
    omega_0 = 2 * math.pi * f_0
    q_factor = series_quality_factor(resistance, inductance, capacitance)
    bandwidth_hz = series_bandwidth(resistance, inductance)

    return "\n".join(
        [
            "## Series RLC resonance",
            "",
            "Start with the series impedance:",
            "",
            "```text",
            "Z = R + j(omega*L - 1/(omega*C))",
            "```",
            "",
            "At resonance, the imaginary part equals zero. That means the",
            "inductive reactance and capacitive reactance have equal magnitude:",
            "",
            "```text",
            "omega_0*L - 1/(omega_0*C) = 0",
            "omega_0*L = 1/(omega_0*C)",
            "omega_0^2 = 1/(L*C)",
            "omega_0 = 1/sqrt(L*C)",
            "f_0 = omega_0/(2*pi)",
            "f_0 = 1/(2*pi*sqrt(L*C))",
            "```",
            "",
            "For the given values:",
            "",
            f"- `R = {resistance:g} ohm`",
            f"- `L = {inductance:g} H`",
            f"- `C = {capacitance:g} F`",
            f"- `omega_0 = {omega_0:g} rad/s`",
            f"- `f_0 = {f_0:g} Hz`",
            f"- `Q = {q_factor:g}`",
            f"- `bandwidth = {bandwidth_hz:g} Hz`",
            "",
            "### Physical meaning",
            "",
            "At resonance, the inductor and capacitor exchange stored energy.",
            "Their reactances cancel in the total series impedance, so the source",
            "sees only the resistance `R`. Current is largest at this frequency",
            "for a fixed sinusoidal source voltage.",
            "",
            "### Common student mistakes",
            "",
            "- Mixing up frequency `f` in Hz with angular frequency `omega` in rad/s.",
            "- Forgetting that capacitor reactance is negative in phasor form.",
            "- Setting `omega*L + 1/(omega*C) = 0` instead of subtracting the capacitive term.",
            "- Reporting `omega_0` as hertz without dividing by `2*pi`.",
        ]
    )


def parallel_rlc_admittance(R: float, L: float, C: float, frequency_hz: float) -> complex:
    """Return parallel RLC admittance: ``Y = 1/R + 1/(j*omega*L) + j*omega*C``."""

    resistance = _positive("R", R)
    inductance = _positive("L", L)
    capacitance = _positive("C", C)
    angular_frequency = omega(_positive("frequency_hz", frequency_hz))
    return (
        1 / resistance
        + 1 / (1j * angular_frequency * inductance)
        + 1j * angular_frequency * capacitance
    )


def parallel_rlc_impedance(R: float, L: float, C: float, frequency_hz: float) -> complex:
    """Return parallel RLC impedance: ``Z = 1/Y``."""

    admittance = parallel_rlc_admittance(R, L, C, frequency_hz)
    if abs(admittance) == 0:
        raise ValueError("equivalent impedance is infinite because admittance is zero")
    return 1 / admittance


resonant_frequency = series_resonance_frequency

__all__ = [
    "explain_series_resonance",
    "parallel_bandwidth",
    "parallel_half_power_frequencies",
    "parallel_quality_factor",
    "parallel_rlc_admittance",
    "parallel_rlc_impedance",
    "resonant_frequency",
    "series_bandwidth",
    "series_half_power_frequencies",
    "series_quality_factor",
    "series_resonance_frequency",
    "series_rlc_impedance",
]
