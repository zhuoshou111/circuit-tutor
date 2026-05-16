import math

import pytest

from circuit_tutor.analysis import (
    complex_power,
    current_divider,
    peak_to_rms,
    power_components,
    power_factor,
    rms_to_peak,
    voltage_divider,
)


def test_voltage_divider_returns_branch_voltages_that_sum_to_source():
    drops = voltage_divider(12 + 0j, 2 + 0j, 4 + 0j)

    assert drops == pytest.approx((4 + 0j, 8 + 0j))
    assert sum(drops, 0j) == pytest.approx(12 + 0j)


def test_voltage_divider_handles_complex_impedances():
    drops = voltage_divider(10 + 0j, 3 + 4j, 5 - 2j)

    assert drops[0] == pytest.approx((10 + 0j) * (3 + 4j) / (8 + 2j))
    assert drops[1] == pytest.approx((10 + 0j) * (5 - 2j) / (8 + 2j))


def test_current_divider_returns_branch_currents_that_sum_to_source():
    currents = current_divider(3 + 0j, 6 + 0j, 3 + 0j)

    assert currents == pytest.approx((1 + 0j, 2 + 0j))
    assert sum(currents, 0j) == pytest.approx(3 + 0j)


def test_complex_power_uses_voltage_times_conjugate_current():
    assert complex_power(120 + 0j, 10 - 5j) == pytest.approx(1200 + 600j)


def test_power_components_report_real_reactive_apparent_and_factor():
    result = power_components(120 + 0j, 10 - 5j)

    assert result["complex_power_va"] == pytest.approx(1200 + 600j)
    assert result["real_power_w"] == pytest.approx(1200)
    assert result["reactive_power_var"] == pytest.approx(600)
    assert result["apparent_power_va"] == pytest.approx(abs(1200 + 600j))
    assert result["power_factor"] == pytest.approx(1200 / abs(1200 + 600j))
    assert result["direction"] == "lagging"


def test_power_factor_reports_leading_lagging_and_unity():
    assert power_factor(120 + 0j, 10 - 5j)["direction"] == "lagging"
    assert power_factor(120 + 0j, 10 + 5j)["direction"] == "leading"
    assert power_factor(120 + 0j, 10 + 0j)["direction"] == "unity"


def test_rms_peak_conversions_are_inverse():
    assert rms_to_peak(10.0) == pytest.approx(10.0 * math.sqrt(2))
    assert peak_to_rms(10.0 * math.sqrt(2)) == pytest.approx(10.0)


@pytest.mark.parametrize(
    ("function", "args"),
    [
        (voltage_divider, (12 + 0j,)),
        (voltage_divider, (12 + 0j, 1 + 1j, -1 - 1j)),
        (current_divider, (3 + 0j,)),
        (current_divider, (3 + 0j, 0 + 0j, 10 + 0j)),
        (rms_to_peak, (-1.0,)),
        (peak_to_rms, (-1.0,)),
    ],
)
def test_analysis_helpers_validate_inputs(function, args):
    with pytest.raises(ValueError):
        function(*args)
