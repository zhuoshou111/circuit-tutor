"""General AC analysis helpers for phasor-domain circuit calculations."""

from __future__ import annotations

import math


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


def _finite_complex(name: str, value: complex) -> complex:
    number = complex(value)
    if not math.isfinite(number.real) or not math.isfinite(number.imag):
        raise ValueError(f"{name} must have finite real and imaginary parts")
    return number


def voltage_divider(source_voltage: complex, *impedances: complex) -> tuple[complex, ...]:
    """Return series branch voltage phasors using ``V_k = V_s * Z_k / Z_total``."""

    if not impedances:
        raise ValueError("at least one impedance is required")

    voltage = _finite_complex("source_voltage", source_voltage)
    values = tuple(
        _finite_complex(f"impedances[{index}]", impedance)
        for index, impedance in enumerate(impedances)
    )
    total = sum(values, start=0j)
    if abs(total) == 0:
        raise ValueError("total series impedance must not be zero")
    return tuple(voltage * impedance / total for impedance in values)


def current_divider(source_current: complex, *impedances: complex) -> tuple[complex, ...]:
    """Return parallel branch current phasors using admittance ratios."""

    if not impedances:
        raise ValueError("at least one impedance is required")

    current = _finite_complex("source_current", source_current)
    values = tuple(
        _finite_complex(f"impedances[{index}]", impedance)
        for index, impedance in enumerate(impedances)
    )
    if any(abs(impedance) == 0 for impedance in values):
        raise ValueError("current divider branch impedances must not be zero")

    admittances = tuple(1 / impedance for impedance in values)
    total_admittance = sum(admittances, start=0j)
    if abs(total_admittance) == 0:
        raise ValueError("total admittance must not be zero")
    return tuple(current * admittance / total_admittance for admittance in admittances)


def complex_power(voltage_rms: complex, current_rms: complex) -> complex:
    """Return complex power from RMS phasors using ``S = V * conj(I)``."""

    voltage = _finite_complex("voltage_rms", voltage_rms)
    current = _finite_complex("current_rms", current_rms)
    return voltage * current.conjugate()


def _power_direction(reactive_power: float) -> str:
    if math.isclose(reactive_power, 0.0, abs_tol=1e-12):
        return "unity"
    if reactive_power > 0:
        return "lagging"
    return "leading"


def power_components(voltage_rms: complex, current_rms: complex) -> dict[str, float | str | complex]:
    """Return real, reactive, apparent power, and power factor from RMS phasors."""

    power = complex_power(voltage_rms, current_rms)
    apparent_power = abs(power)
    return {
        "complex_power_va": power,
        "real_power_w": power.real,
        "reactive_power_var": power.imag,
        "apparent_power_va": apparent_power,
        "power_factor": 0.0 if apparent_power == 0 else abs(power.real) / apparent_power,
        "direction": _power_direction(power.imag),
    }


def power_factor(voltage_rms: complex, current_rms: complex) -> dict[str, float | str]:
    """Return power factor magnitude, direction, and phase angle in degrees."""

    components = power_components(voltage_rms, current_rms)
    power = complex(components["complex_power_va"])
    return {
        "power_factor": float(components["power_factor"]),
        "direction": str(components["direction"]),
        "phase_angle_deg": math.degrees(math.atan2(power.imag, power.real)),
    }


def rms_to_peak(value_rms: float) -> float:
    """Convert a sinusoidal RMS amplitude to peak amplitude."""

    return _nonnegative("value_rms", value_rms) * math.sqrt(2)


def peak_to_rms(value_peak: float) -> float:
    """Convert a sinusoidal peak amplitude to RMS amplitude."""

    return _nonnegative("value_peak", value_peak) / math.sqrt(2)


__all__ = [
    "complex_power",
    "current_divider",
    "peak_to_rms",
    "power_components",
    "power_factor",
    "rms_to_peak",
    "voltage_divider",
]
