"""Small series RLC demo for CircuitTutor."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from circuit_tutor.resonance import (  # noqa: E402
    series_resonance_frequency,
    series_quality_factor,
    series_rlc_impedance,
)
from circuit_tutor.visualization import (  # noqa: E402
    plot_series_rlc_current_response,
    plot_series_rlc_impedance_response,
    plot_series_rlc_phase_response,
)


def main() -> None:
    resistance = 10.0
    inductance = 0.1
    capacitance = 10e-6
    frequency = series_resonance_frequency(inductance, capacitance)

    impedance = series_rlc_impedance(resistance, inductance, capacitance, frequency)
    q_factor = series_quality_factor(resistance, inductance, capacitance)

    print("Series RLC demo")
    print(f"Resonant frequency: {frequency:.3f} Hz")
    print(f"Impedance at resonance: {impedance:.3f} ohm")
    print(f"Q factor: {q_factor:.3f}")

    output_dir = Path(__file__).resolve().parent
    f_min = frequency / 10
    f_max = frequency * 10
    plot_series_rlc_impedance_response(
        resistance,
        inductance,
        capacitance,
        f_min,
        f_max,
        save_path=output_dir / "series_rlc_impedance_response.png",
    )
    plot_series_rlc_phase_response(
        resistance,
        inductance,
        capacitance,
        f_min,
        f_max,
        save_path=output_dir / "series_rlc_phase_response.png",
    )
    plot_series_rlc_current_response(
        resistance,
        inductance,
        capacitance,
        voltage_rms=10.0,
        f_min=f_min,
        f_max=f_max,
        save_path=output_dir / "series_rlc_current_response.png",
    )
    print("Saved response plots in examples/.")


if __name__ == "__main__":
    main()
