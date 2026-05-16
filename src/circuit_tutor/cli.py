"""Beginner-friendly command-line interface for CircuitTutor."""

from __future__ import annotations

import argparse

from .impedance import (
    capacitor_impedance,
    impedance_polar,
    inductor_impedance,
    resistor_impedance,
)
from .phasor import format_complex, format_number
from .resonance import (
    series_bandwidth,
    series_quality_factor,
    series_resonance_frequency,
    series_rlc_impedance,
)


def build_parser() -> argparse.ArgumentParser:
    """Create the CircuitTutor CLI parser."""

    parser = argparse.ArgumentParser(
        prog="circuit-tutor",
        description="Educational circuit calculations with formulas and explanations.",
    )
    subparsers = parser.add_subparsers(dest="topic", required=True)

    impedance = subparsers.add_parser("impedance", help="Calculate component impedance.")
    impedance_subparsers = impedance.add_subparsers(dest="component", required=True)

    resistor = impedance_subparsers.add_parser("resistor", help="Resistor impedance.")
    resistor.add_argument("--R", type=float, required=True, help="Resistance in ohms.")
    resistor.set_defaults(handler=_handle_impedance_resistor)

    inductor = impedance_subparsers.add_parser("inductor", help="Inductor impedance.")
    inductor.add_argument("--L", type=float, required=True, help="Inductance in henries.")
    inductor.add_argument("--f", type=float, required=True, help="Frequency in hertz.")
    inductor.set_defaults(handler=_handle_impedance_inductor)

    capacitor = impedance_subparsers.add_parser("capacitor", help="Capacitor impedance.")
    capacitor.add_argument("--C", type=float, required=True, help="Capacitance in farads.")
    capacitor.add_argument("--f", type=float, required=True, help="Frequency in hertz.")
    capacitor.set_defaults(handler=_handle_impedance_capacitor)

    rlc = subparsers.add_parser("rlc", help="Analyze simple RLC circuits.")
    rlc_subparsers = rlc.add_subparsers(dest="analysis", required=True)

    series = rlc_subparsers.add_parser("series", help="Series RLC impedance.")
    _add_rlc_values(series, include_frequency=True)
    series.set_defaults(handler=_handle_rlc_series)

    resonance = rlc_subparsers.add_parser("resonance", help="Series RLC resonance.")
    _add_rlc_values(resonance, include_frequency=False)
    resonance.set_defaults(handler=_handle_rlc_resonance)

    return parser


def _add_rlc_values(parser: argparse.ArgumentParser, *, include_frequency: bool) -> None:
    parser.add_argument("--R", type=float, required=True, help="Resistance in ohms.")
    parser.add_argument("--L", type=float, required=True, help="Inductance in henries.")
    parser.add_argument("--C", type=float, required=True, help="Capacitance in farads.")
    if include_frequency:
        parser.add_argument("--f", type=float, required=True, help="Frequency in hertz.")


def _print_impedance_report(
    *,
    title: str,
    impedance: complex,
    formula: str,
    explanation: str,
    extra_lines: list[str] | None = None,
) -> None:
    polar = impedance_polar(impedance)
    print(title)
    print(f"Rectangular: {format_complex(impedance)}")
    print(f"Magnitude: {format_number(polar['magnitude'])} ohm")
    print(f"Phase: {format_number(polar['phase_deg'])} deg")
    print(f"Formula: {formula}")
    if extra_lines:
        for line in extra_lines:
            print(line)
    print(f"Explanation: {explanation}")


def _handle_impedance_resistor(args: argparse.Namespace) -> int:
    impedance = resistor_impedance(args.R)
    _print_impedance_report(
        title="Resistor impedance",
        impedance=impedance,
        formula="Z_R = R",
        explanation="A resistor has no phase shift in the ideal phasor model.",
    )
    return 0


def _handle_impedance_inductor(args: argparse.Namespace) -> int:
    impedance = inductor_impedance(args.L, args.f)
    _print_impedance_report(
        title="Inductor impedance",
        impedance=impedance,
        formula="Z_L = j*omega*L, where omega = 2*pi*f",
        explanation="An ideal inductor has positive imaginary impedance, so current lags voltage.",
    )
    return 0


def _handle_impedance_capacitor(args: argparse.Namespace) -> int:
    impedance = capacitor_impedance(args.C, args.f)
    _print_impedance_report(
        title="Capacitor impedance",
        impedance=impedance,
        formula="Z_C = 1/(j*omega*C), where omega = 2*pi*f",
        explanation="An ideal capacitor has negative imaginary impedance, so current leads voltage.",
    )
    return 0


def _handle_rlc_series(args: argparse.Namespace) -> int:
    impedance = series_rlc_impedance(args.R, args.L, args.C, args.f)
    _print_impedance_report(
        title="Series RLC impedance",
        impedance=impedance,
        formula="Z = R + j(omega*L - 1/(omega*C))",
        explanation="The imaginary part is the net reactance from the inductor and capacitor.",
    )
    return 0


def _handle_rlc_resonance(args: argparse.Namespace) -> int:
    f_0 = series_resonance_frequency(args.L, args.C)
    impedance = series_rlc_impedance(args.R, args.L, args.C, f_0)
    q_factor = series_quality_factor(args.R, args.L, args.C)
    bandwidth = series_bandwidth(args.R, args.L)
    _print_impedance_report(
        title="Series RLC resonance",
        impedance=impedance,
        formula="f0 = 1/(2*pi*sqrt(L*C))",
        extra_lines=[
            f"Resonance frequency: {format_number(f_0)} Hz",
            f"Quality factor Q: {format_number(q_factor)}",
            f"Bandwidth: {format_number(bandwidth)} Hz",
        ],
        explanation="At resonance, inductive and capacitive reactance cancel, leaving only R.",
    )
    return 0


def main(argv: list[str] | None = None) -> int:
    """Run the CircuitTutor command-line interface."""

    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.handler(args)
    except ValueError as exc:
        parser.error(str(exc))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
