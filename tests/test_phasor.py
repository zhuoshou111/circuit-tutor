import math

import pytest

from circuit_tutor.phasor import (
    format_polar,
    format_phasor,
    from_polar,
    phase_difference_degrees,
    phasor_sum,
    to_polar,
)


def test_to_polar_returns_magnitude_and_phase():
    magnitude, phase_rad, phase_deg = to_polar(1 + 1j)

    assert magnitude == pytest.approx(math.sqrt(2))
    assert phase_rad == pytest.approx(math.pi / 4)
    assert phase_deg == pytest.approx(45.0)


def test_from_polar_builds_complex_phasor():
    assert from_polar(2.0, 90.0) == pytest.approx(2j)


def test_phasor_sum_adds_values():
    assert phasor_sum(1 + 1j, 2 - 3j, -1 + 0j) == pytest.approx(2 - 2j)


def test_phase_difference_degrees_returns_target_minus_reference():
    assert phase_difference_degrees(1 + 0j, 1j) == pytest.approx(90.0)
    assert phase_difference_degrees(1j, 1 + 0j) == pytest.approx(-90.0)


def test_format_polar_matches_student_friendly_angle_format():
    assert format_polar(1j, unit="V") == "1 angle 90 deg V"
    assert format_phasor(1j, unit="V") == "1 angle 90 deg V"


@pytest.mark.parametrize(
    "bad_value",
    [
        complex(float("nan"), 0),
        complex(0, float("nan")),
        complex(float("inf"), 0),
        complex(0, float("-inf")),
    ],
)
def test_new_phasor_helpers_reject_nonfinite_values(bad_value):
    with pytest.raises(ValueError):
        phasor_sum(1 + 0j, bad_value)

    with pytest.raises(ValueError):
        phase_difference_degrees(1 + 0j, bad_value)

    with pytest.raises(ValueError):
        format_polar(bad_value)
