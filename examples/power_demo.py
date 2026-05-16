"""Small AC power demo for CircuitTutor."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from circuit_tutor.analysis import power_components  # noqa: E402
from circuit_tutor.phasor import format_complex, format_number  # noqa: E402


def main() -> None:
    voltage_rms = 120 + 0j
    current_rms = 10 - 5j
    components = power_components(voltage_rms, current_rms)

    print("AC power demo")
    print(f"Voltage phasor: {format_complex(voltage_rms, unit='V')}")
    print(f"Current phasor: {format_complex(current_rms, unit='A')}")
    print(f"Complex power: {format_complex(complex(components['complex_power_va']), unit='VA')}")
    print(f"Real power: {format_number(float(components['real_power_w']))} W")
    print(f"Reactive power: {format_number(float(components['reactive_power_var']))} var")
    print(f"Power factor: {format_number(float(components['power_factor']))} {components['direction']}")


if __name__ == "__main__":
    main()
