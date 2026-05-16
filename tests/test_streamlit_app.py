import math
import runpy
from pathlib import Path

import pytest

from circuit_tutor.app import (
    build_series_rlc_summary,
    chinese_common_mistakes,
    chinese_series_derivation,
    validate_frequency_sweep,
    validate_positive_parameters,
)


def test_app_file_can_be_loaded_like_streamlit_script():
    namespace = runpy.run_path(Path("src/circuit_tutor/app.py"))

    assert "main" in namespace


def test_validate_positive_parameters_returns_chinese_errors():
    errors = validate_positive_parameters({"电阻 R": 0.0, "电容 C": -1e-6})

    assert "电阻 R 必须大于 0。" in errors
    assert "电容 C 必须大于 0。" in errors


def test_validate_frequency_sweep_requires_valid_range():
    errors = validate_frequency_sweep(f_min=1_000.0, f_max=100.0, num_points=0)

    assert "起始频率必须小于终止频率。" in errors
    assert "采样点数必须至少为 2。" in errors


def test_validate_frequency_sweep_handles_non_numeric_values():
    errors = validate_frequency_sweep(f_min="bad", f_max=100.0, num_points=10)

    assert "起始频率 必须是数字。" in errors


def test_build_series_rlc_summary_contains_expected_resonance_values():
    summary = build_series_rlc_summary(
        R=10.0,
        L=0.1,
        C=10e-6,
        frequency_hz=1_000.0 / (2 * math.pi),
        voltage_rms=10.0,
    )

    assert summary["impedance"].real == pytest.approx(10.0)
    assert summary["resonance_frequency_hz"] == pytest.approx(1_000.0 / (2 * math.pi))
    assert summary["quality_factor"] == pytest.approx(10.0)
    assert summary["bandwidth_hz"] == pytest.approx(100.0 / (2 * math.pi))


def test_chinese_explanations_include_required_learning_points():
    derivation = chinese_series_derivation()
    mistakes = chinese_common_mistakes()

    assert "Z = R + j(\\omega L - \\frac{1}{\\omega C})" in derivation
    assert "\\operatorname{Im}(Z) = 0" in derivation
    assert "串联 RLC 电路" in mistakes
    assert "忘记 2\\pi" in mistakes
