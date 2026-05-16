"""Small parallel RLC demo for CircuitTutor."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from circuit_tutor.resonance import (  # noqa: E402
    parallel_bandwidth,
    parallel_quality_factor,
    parallel_rlc_impedance,
    series_resonance_frequency,
)
from circuit_tutor.visualization import (  # noqa: E402
    plot_parallel_rlc_impedance_response,
    plot_parallel_rlc_phase_response,
)


def main() -> None:
    resistance = 1_000.0
    inductance = 0.1
    capacitance = 10e-6
    frequency = series_resonance_frequency(inductance, capacitance)

    impedance = parallel_rlc_impedance(resistance, inductance, capacitance, frequency)
    q_factor = parallel_quality_factor(resistance, inductance, capacitance)
    bandwidth = parallel_bandwidth(resistance, capacitance)

    print("Parallel RLC demo")
    print(f"Resonant frequency: {frequency:.3f} Hz")
    print(f"Impedance at resonance: {impedance:.3f} ohm")
    print(f"Q factor: {q_factor:.3f}")
    print(f"Bandwidth: {bandwidth:.3f} Hz")

    output_dir = Path(__file__).resolve().parent
    f_min = frequency / 10
    f_max = frequency * 10
    plot_parallel_rlc_impedance_response(
        resistance,
        inductance,
        capacitance,
        f_min,
        f_max,
        save_path=output_dir / "parallel_rlc_impedance_response.png",
        mark_resonance=True,
    )
    plot_parallel_rlc_phase_response(
        resistance,
        inductance,
        capacitance,
        f_min,
        f_max,
        save_path=output_dir / "parallel_rlc_phase_response.png",
        mark_resonance=True,
    )
    print("Saved response plots in examples/.")


if __name__ == "__main__":
    main()
