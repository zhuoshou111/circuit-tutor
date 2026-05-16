"""Beginner-friendly command-line interface for CircuitTutor."""

from __future__ import annotations

import argparse

from .analysis import (
    current_divider,
    peak_to_rms,
    power_components,
    rms_to_peak,
    voltage_divider,
)
from .impedance import (
    capacitor_impedance,
    impedance_polar,
    inductor_impedance,
    resistor_impedance,
)
from .phasor import format_complex, format_number
from .resonance import (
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

    parallel = rlc_subparsers.add_parser("parallel", help="Parallel RLC impedance.")
    _add_rlc_values(parallel, include_frequency=True)
    parallel.set_defaults(handler=_handle_rlc_parallel)

    resonance = rlc_subparsers.add_parser("resonance", help="Series RLC resonance.")
    _add_rlc_values(resonance, include_frequency=False)
    resonance.set_defaults(handler=_handle_rlc_resonance)

    half_power = rlc_subparsers.add_parser("half-power", help="RLC half-power frequencies.")
    half_power_subparsers = half_power.add_subparsers(dest="connection", required=True)

    half_power_series = half_power_subparsers.add_parser(
        "series",
        help="Series RLC half-power frequencies.",
    )
    _add_rlc_values(half_power_series, include_frequency=False)
    half_power_series.set_defaults(handler=_handle_rlc_half_power_series)

    half_power_parallel = half_power_subparsers.add_parser(
        "parallel",
        help="Parallel RLC half-power frequencies.",
    )
    _add_rlc_values(half_power_parallel, include_frequency=False)
    half_power_parallel.set_defaults(handler=_handle_rlc_half_power_parallel)

    divider = subparsers.add_parser("divider", help="Analyze simple phasor dividers.")
    divider_subparsers = divider.add_subparsers(dest="divider_type", required=True)

    voltage = divider_subparsers.add_parser("voltage", help="Series voltage divider.")
    _add_complex_argument(voltage, "V", "Source voltage phasor.")
    _add_repeated_impedance_arguments(voltage)
    voltage.set_defaults(handler=_handle_divider_voltage)

    current = divider_subparsers.add_parser("current", help="Parallel current divider.")
    _add_complex_argument(current, "I", "Source current phasor.")
    _add_repeated_impedance_arguments(current)
    current.set_defaults(handler=_handle_divider_current)

    power = subparsers.add_parser("power", help="Analyze AC power from RMS phasors.")
    power_subparsers = power.add_subparsers(dest="power_type", required=True)

    ac_power = power_subparsers.add_parser("ac", help="AC complex power.")
    _add_complex_argument(ac_power, "V", "RMS voltage phasor.")
    _add_complex_argument(ac_power, "I", "RMS current phasor.")
    ac_power.set_defaults(handler=_handle_power_ac)

    convert = subparsers.add_parser("convert", help="Convert common sinusoidal amplitudes.")
    convert_subparsers = convert.add_subparsers(dest="conversion", required=True)

    rms_peak = convert_subparsers.add_parser("rms-peak", help="Convert RMS to peak.")
    rms_peak.add_argument("--rms", type=float, required=True, help="RMS amplitude.")
    rms_peak.set_defaults(handler=_handle_convert_rms_peak)

    peak_rms = convert_subparsers.add_parser("peak-rms", help="Convert peak to RMS.")
    peak_rms.add_argument("--peak", type=float, required=True, help="Peak amplitude.")
    peak_rms.set_defaults(handler=_handle_convert_peak_rms)

    return parser


def _add_rlc_values(parser: argparse.ArgumentParser, *, include_frequency: bool) -> None:
    parser.add_argument("--R", type=float, required=True, help="Resistance in ohms.")
    parser.add_argument("--L", type=float, required=True, help="Inductance in henries.")
    parser.add_argument("--C", type=float, required=True, help="Capacitance in farads.")
    if include_frequency:
        parser.add_argument("--f", type=float, required=True, help="Frequency in hertz.")


def _add_complex_argument(parser: argparse.ArgumentParser, name: str, help_text: str) -> None:
    parser.add_argument(
        f"--{name}-real",
        type=float,
        required=True,
        dest=f"{name}_real",
        help=f"Real part of {help_text}",
    )
    parser.add_argument(
        f"--{name}-imag",
        type=float,
        required=True,
        dest=f"{name}_imag",
        help=f"Imaginary part of {help_text}",
    )


def _add_repeated_impedance_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--Z-real",
        type=float,
        action="append",
        required=True,
        dest="Z_real",
        help="Real part of one branch impedance. Repeat with --Z-imag.",
    )
    parser.add_argument(
        "--Z-imag",
        type=float,
        action="append",
        required=True,
        dest="Z_imag",
        help="Imaginary part of one branch impedance. Repeat with --Z-real.",
    )


def _complex_from_parts(real: float, imag: float) -> complex:
    return complex(real, imag)


def _impedances_from_args(args: argparse.Namespace) -> tuple[complex, ...]:
    if len(args.Z_real) != len(args.Z_imag):
        raise ValueError("use the same number of --Z-real and --Z-imag values")
    return tuple(complex(real, imag) for real, imag in zip(args.Z_real, args.Z_imag))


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


def _handle_rlc_parallel(args: argparse.Namespace) -> int:
    admittance = parallel_rlc_admittance(args.R, args.L, args.C, args.f)
    impedance = parallel_rlc_impedance(args.R, args.L, args.C, args.f)
    q_factor = parallel_quality_factor(args.R, args.L, args.C)
    bandwidth = parallel_bandwidth(args.R, args.C)
    _print_impedance_report(
        title="Parallel RLC impedance",
        impedance=impedance,
        formula="Y = 1/R + 1/(j*omega*L) + j*omega*C, Z = 1/Y",
        extra_lines=[
            f"Admittance: {format_complex(admittance, unit='S')}",
            f"Quality factor Q: {format_number(q_factor)}",
            f"Bandwidth: {format_number(bandwidth)} Hz",
        ],
        explanation="Parallel RLC analysis adds branch admittances before taking the reciprocal.",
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


def _handle_rlc_half_power_series(args: argparse.Namespace) -> int:
    lower_hz, upper_hz = series_half_power_frequencies(args.R, args.L, args.C)
    bandwidth = series_bandwidth(args.R, args.L)
    print("Series RLC half-power frequencies")
    print(f"Lower frequency: {format_number(lower_hz)} Hz")
    print(f"Upper frequency: {format_number(upper_hz)} Hz")
    print(f"Bandwidth: {format_number(bandwidth)} Hz")
    print("Formula: solve |omega*L - 1/(omega*C)| = R, then f = omega/(2*pi)")
    print("Explanation: These are the fixed-voltage current half-power points.")
    return 0


def _handle_rlc_half_power_parallel(args: argparse.Namespace) -> int:
    lower_hz, upper_hz = parallel_half_power_frequencies(args.R, args.L, args.C)
    bandwidth = parallel_bandwidth(args.R, args.C)
    print("Parallel RLC half-power frequencies")
    print(f"Lower frequency: {format_number(lower_hz)} Hz")
    print(f"Upper frequency: {format_number(upper_hz)} Hz")
    print(f"Bandwidth: {format_number(bandwidth)} Hz")
    print("Formula: solve |omega*C - 1/(omega*L)| = 1/R, then f = omega/(2*pi)")
    print("Explanation: These are the fixed-current impedance half-power points.")
    return 0


def _handle_divider_voltage(args: argparse.Namespace) -> int:
    source_voltage = _complex_from_parts(args.V_real, args.V_imag)
    impedances = _impedances_from_args(args)
    drops = voltage_divider(source_voltage, *impedances)
    print("Voltage divider")
    for index, voltage in enumerate(drops, start=1):
        print(f"Branch {index} voltage: {format_complex(voltage, unit='V')}")
    print("Formula: V_k = V_source * Z_k / sum(Z)")
    print("Explanation: Series components share current, so voltage divides in proportion to impedance.")
    return 0


def _handle_divider_current(args: argparse.Namespace) -> int:
    source_current = _complex_from_parts(args.I_real, args.I_imag)
    impedances = _impedances_from_args(args)
    currents = current_divider(source_current, *impedances)
    print("Current divider")
    for index, current in enumerate(currents, start=1):
        print(f"Branch {index} current: {format_complex(current, unit='A')}")
    print("Formula: I_k = I_source * Y_k / sum(Y), where Y_k = 1/Z_k")
    print("Explanation: Parallel branches share voltage, so current divides in proportion to admittance.")
    return 0


def _handle_power_ac(args: argparse.Namespace) -> int:
    voltage = _complex_from_parts(args.V_real, args.V_imag)
    current = _complex_from_parts(args.I_real, args.I_imag)
    components = power_components(voltage, current)
    print("AC power")
    print(f"Complex power: {format_complex(complex(components['complex_power_va']), unit='VA')}")
    print(f"Real power: {format_number(float(components['real_power_w']))} W")
    print(f"Reactive power: {format_number(float(components['reactive_power_var']))} var")
    print(f"Apparent power: {format_number(float(components['apparent_power_va']))} VA")
    print(
        "Power factor: "
        f"{format_number(float(components['power_factor']))} {components['direction']}"
    )
    print("Formula: S = V_rms * conj(I_rms)")
    print("Explanation: Positive reactive power is lagging; negative reactive power is leading.")
    return 0


def _handle_convert_rms_peak(args: argparse.Namespace) -> int:
    peak = rms_to_peak(args.rms)
    print("RMS to peak conversion")
    print(f"Peak value: {format_number(peak)}")
    print("Formula: peak = RMS * sqrt(2)")
    print("Explanation: This conversion assumes a sinusoidal waveform.")
    return 0


def _handle_convert_peak_rms(args: argparse.Namespace) -> int:
    rms = peak_to_rms(args.peak)
    print("Peak to RMS conversion")
    print(f"RMS value: {format_number(rms)}")
    print("Formula: RMS = peak / sqrt(2)")
    print("Explanation: This conversion assumes a sinusoidal waveform.")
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
