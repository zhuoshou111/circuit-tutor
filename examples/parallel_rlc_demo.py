"""Small parallel RLC demo for CircuitTutor."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from circuit_tutor.resonance import (  # noqa: E402
    parallel_rlc_impedance,
    series_resonance_frequency,
)


def main() -> None:
    resistance = 1_000.0
    inductance = 0.1
    capacitance = 10e-6
    frequency = series_resonance_frequency(inductance, capacitance)

    impedance = parallel_rlc_impedance(resistance, inductance, capacitance, frequency)

    print("Parallel RLC demo")
    print(f"Resonant frequency: {frequency:.3f} Hz")
    print(f"Impedance at resonance: {impedance:.3f} ohm")


if __name__ == "__main__":
    main()
