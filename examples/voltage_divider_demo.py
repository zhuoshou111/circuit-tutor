"""Small phasor voltage-divider demo for CircuitTutor."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from circuit_tutor.analysis import voltage_divider  # noqa: E402
from circuit_tutor.phasor import format_complex  # noqa: E402


def main() -> None:
    source_voltage = 12 + 0j
    impedances = (2 + 0j, 4 + 0j, 0 + 3j)
    drops = voltage_divider(source_voltage, *impedances)

    print("Voltage divider demo")
    print(f"Source voltage: {format_complex(source_voltage, unit='V')}")
    for index, (impedance, drop) in enumerate(zip(impedances, drops), start=1):
        print(
            f"Branch {index}: Z = {format_complex(impedance)}, "
            f"V = {format_complex(drop, unit='V')}"
        )
    print(f"Voltage sum: {format_complex(sum(drops, 0j), unit='V')}")


if __name__ == "__main__":
    main()
