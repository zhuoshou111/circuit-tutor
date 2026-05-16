import math

import pytest

from circuit_tutor.impedance import (
    capacitor_impedance,
    explain_impedance_component,
    impedance_polar,
    inductor_impedance,
    omega,
    parallel_impedance,
    resistor_impedance,
    series_impedance,
)


def test_omega_converts_frequency_to_angular_frequency():
    assert omega(60.0) == pytest.approx(2 * math.pi * 60.0)


def test_resistor_impedance_is_real():
    assert resistor_impedance(47.0) == pytest.approx(47 + 0j)


def test_inductor_impedance_uses_frequency_hz():
    assert inductor_impedance(0.01, 1_000.0) == pytest.approx(20j * math.pi)


def test_capacitor_impedance_uses_frequency_hz():
    expected = 1 / (1j * 2 * math.pi * 1_000.0 * 100e-6)

    assert capacitor_impedance(100e-6, 1_000.0) == pytest.approx(expected)


def test_series_impedance_adds_variadic_terms():
    assert series_impedance(10 + 0j, 5j, -2j) == pytest.approx(10 + 3j)


def test_parallel_impedance_uses_reciprocal_sum():
    result = parallel_impedance(10 + 0j, 0 + 10j)

    assert result == pytest.approx(5 + 5j)


def test_impedance_polar_returns_magnitude_and_phase():
    polar = impedance_polar(1 + 1j)

    assert polar["magnitude"] == pytest.approx(math.sqrt(2))
    assert polar["phase_rad"] == pytest.approx(math.pi / 4)
    assert polar["phase_deg"] == pytest.approx(45.0)


def test_explain_impedance_component_returns_markdown_derivation():
    explanation = explain_impedance_component("capacitor", 100e-6, 1_000.0)

    assert explanation.startswith("## Capacitor impedance")
    assert "omega = 2*pi*f" in explanation
    assert "Z_C = 1/(j*omega*C)" in explanation


@pytest.mark.parametrize(
    ("function", "args"),
    [
        (omega, (-1.0,)),
        (resistor_impedance, (-1.0,)),
        (inductor_impedance, (-0.1, 1_000.0)),
        (inductor_impedance, (0.1, -1_000.0)),
        (capacitor_impedance, (0.0, 1_000.0)),
        (capacitor_impedance, (100e-6, 0.0)),
        (capacitor_impedance, (100e-6, -1_000.0)),
    ],
)
def test_impedance_functions_validate_inputs(function, args):
    with pytest.raises(ValueError):
        function(*args)


def test_series_and_parallel_require_at_least_one_impedance():
    with pytest.raises(ValueError):
        series_impedance()

    with pytest.raises(ValueError):
        parallel_impedance()


@pytest.mark.parametrize(
    "bad_impedance",
    [
        complex(float("nan"), 0),
        complex(0, float("nan")),
        complex(float("inf"), 0),
        complex(0, float("-inf")),
    ],
)
def test_combination_and_polar_helpers_reject_nonfinite_impedances(bad_impedance):
    with pytest.raises(ValueError):
        series_impedance(10 + 0j, bad_impedance)

    with pytest.raises(ValueError):
        parallel_impedance(10 + 0j, bad_impedance)

    with pytest.raises(ValueError):
        impedance_polar(bad_impedance)
