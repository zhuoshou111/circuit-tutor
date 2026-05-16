import math

import pytest

from circuit_tutor.resonance import (
    explain_series_resonance,
    parallel_bandwidth,
    parallel_half_power_frequencies,
    parallel_quality_factor,
    parallel_rlc_admittance,
    parallel_rlc_impedance,
    series_bandwidth,
    series_half_power_frequencies,
    series_quality_factor,
    series_resonance_frequency,
    series_rlc_impedance,
)


def test_series_resonance_frequency_matches_known_values():
    frequency = series_resonance_frequency(L=0.1, C=10e-6)

    assert frequency == pytest.approx(1_000.0 / (2 * math.pi))


def test_series_rlc_impedance_is_resistive_at_resonance():
    frequency = series_resonance_frequency(L=0.1, C=10e-6)

    impedance = series_rlc_impedance(R=10.0, L=0.1, C=10e-6, frequency_hz=frequency)

    assert impedance.real == pytest.approx(10.0)
    assert impedance.imag == pytest.approx(0.0, abs=1e-9)


def test_series_quality_factor_uses_equivalent_formulas():
    q = series_quality_factor(R=10.0, L=0.1, C=10e-6)

    assert q == pytest.approx(10.0)


def test_series_bandwidth_returns_hz_bandwidth():
    bandwidth_hz = series_bandwidth(R=10.0, L=0.1)

    assert bandwidth_hz == pytest.approx(100.0 / (2 * math.pi))


def test_parallel_rlc_admittance_matches_branch_sum():
    admittance = parallel_rlc_admittance(
        R=1_000.0,
        L=0.1,
        C=10e-6,
        frequency_hz=1_000.0 / (2 * math.pi),
    )

    assert admittance == pytest.approx(0.001 + 0j)


def test_parallel_rlc_impedance_is_inverse_of_admittance():
    frequency = series_resonance_frequency(L=0.1, C=10e-6)

    impedance = parallel_rlc_impedance(
        R=1_000.0,
        L=0.1,
        C=10e-6,
        frequency_hz=frequency,
    )

    assert impedance == pytest.approx(1_000.0 + 0j)


def test_parallel_quality_factor_uses_ideal_parallel_formula():
    q = parallel_quality_factor(R=1_000.0, L=0.1, C=10e-6)

    assert q == pytest.approx(10.0)


def test_parallel_bandwidth_returns_hz_bandwidth():
    bandwidth_hz = parallel_bandwidth(R=1_000.0, C=10e-6)

    assert bandwidth_hz == pytest.approx(100.0 / (2 * math.pi))


def test_series_half_power_frequencies_bracket_resonance_and_match_bandwidth():
    lower_hz, upper_hz = series_half_power_frequencies(R=10.0, L=0.1, C=10e-6)
    resonance_hz = series_resonance_frequency(L=0.1, C=10e-6)

    assert lower_hz < resonance_hz < upper_hz
    assert upper_hz - lower_hz == pytest.approx(series_bandwidth(R=10.0, L=0.1))


def test_parallel_half_power_frequencies_bracket_resonance_and_match_bandwidth():
    lower_hz, upper_hz = parallel_half_power_frequencies(R=1_000.0, L=0.1, C=10e-6)
    resonance_hz = series_resonance_frequency(L=0.1, C=10e-6)

    assert lower_hz < resonance_hz < upper_hz
    assert upper_hz - lower_hz == pytest.approx(parallel_bandwidth(R=1_000.0, C=10e-6))


def test_explain_series_resonance_contains_required_derivation_steps():
    explanation = explain_series_resonance(R=10.0, L=0.1, C=10e-6)

    assert explanation.startswith("## Series RLC resonance")
    assert "Z = R + j(omega*L - 1/(omega*C))" in explanation
    assert "imaginary part equals zero" in explanation
    assert "omega_0*L = 1/(omega_0*C)" in explanation
    assert "omega_0 = 1/sqrt(L*C)" in explanation
    assert "f_0 = 1/(2*pi*sqrt(L*C))" in explanation
    assert "physical meaning" in explanation.lower()
    assert "common student mistakes" in explanation.lower()


@pytest.mark.parametrize(
    ("function", "kwargs"),
    [
        (series_rlc_impedance, {"R": -1.0, "L": 0.1, "C": 10e-6, "frequency_hz": 1.0}),
        (series_rlc_impedance, {"R": 1.0, "L": 0.0, "C": 10e-6, "frequency_hz": 1.0}),
        (series_rlc_impedance, {"R": 1.0, "L": 0.1, "C": 0.0, "frequency_hz": 1.0}),
        (series_rlc_impedance, {"R": 1.0, "L": 0.1, "C": 10e-6, "frequency_hz": 0.0}),
        (series_resonance_frequency, {"L": -0.1, "C": 10e-6}),
        (series_quality_factor, {"R": 0.0, "L": 0.1, "C": 10e-6}),
        (series_bandwidth, {"R": 10.0, "L": 0.0}),
        (parallel_rlc_admittance, {"R": 0.0, "L": 0.1, "C": 10e-6, "frequency_hz": 1.0}),
        (parallel_rlc_impedance, {"R": 1_000.0, "L": 0.1, "C": 10e-6, "frequency_hz": -1.0}),
        (parallel_quality_factor, {"R": 0.0, "L": 0.1, "C": 10e-6}),
        (parallel_bandwidth, {"R": 1_000.0, "C": 0.0}),
        (series_half_power_frequencies, {"R": 0.0, "L": 0.1, "C": 10e-6}),
        (parallel_half_power_frequencies, {"R": 1_000.0, "L": 0.0, "C": 10e-6}),
    ],
)
def test_resonance_functions_validate_inputs(function, kwargs):
    with pytest.raises(ValueError):
        function(**kwargs)
