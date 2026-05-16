import pytest

from circuit_tutor.cli import main


@pytest.mark.parametrize(
    "argv",
    [
        ["impedance", "resistor", "--R", "100"],
        ["impedance", "inductor", "--L", "0.01", "--f", "1000"],
        ["impedance", "capacitor", "--C", "1e-6", "--f", "1000"],
        ["rlc", "series", "--R", "10", "--L", "0.01", "--C", "1e-6", "--f", "1000"],
        ["rlc", "resonance", "--R", "10", "--L", "0.01", "--C", "1e-6"],
    ],
)
def test_cli_commands_print_student_friendly_impedance_output(argv, capsys):
    exit_code = main(argv)

    output = capsys.readouterr().out

    assert exit_code == 0
    assert "Rectangular:" in output
    assert "Magnitude:" in output
    assert "Phase:" in output
    assert "Formula:" in output
    assert "Explanation:" in output


def test_cli_resistor_command_reports_expected_values(capsys):
    main(["impedance", "resistor", "--R", "100"])

    output = capsys.readouterr().out

    assert "Z_R = R" in output
    assert "100 ohm" in output
    assert "0 deg" in output


def test_cli_rlc_resonance_reports_resonance_formula(capsys):
    main(["rlc", "resonance", "--R", "10", "--L", "0.01", "--C", "1e-6"])

    output = capsys.readouterr().out

    assert "f0 = 1/(2*pi*sqrt(L*C))" in output
    assert "At resonance" in output


@pytest.mark.parametrize(
    ("argv", "expected_snippets"),
    [
        (
            [
                "divider",
                "voltage",
                "--V-real",
                "12",
                "--V-imag",
                "0",
                "--Z-real",
                "2",
                "--Z-imag",
                "0",
                "--Z-real",
                "4",
                "--Z-imag",
                "0",
            ],
            ["Voltage divider", "Branch 1 voltage", "Formula:", "Explanation:"],
        ),
        (
            [
                "divider",
                "current",
                "--I-real",
                "3",
                "--I-imag",
                "0",
                "--Z-real",
                "6",
                "--Z-imag",
                "0",
                "--Z-real",
                "3",
                "--Z-imag",
                "0",
            ],
            ["Current divider", "Branch 1 current", "Formula:", "Explanation:"],
        ),
        (
            ["power", "ac", "--V-real", "120", "--V-imag", "0", "--I-real", "10", "--I-imag", "-5"],
            ["AC power", "Real power", "Reactive power", "Power factor", "Formula:"],
        ),
        (
            ["convert", "rms-peak", "--rms", "10"],
            ["RMS to peak conversion", "Peak value", "Formula:", "Explanation:"],
        ),
        (
            ["convert", "peak-rms", "--peak", "14.1421356237"],
            ["Peak to RMS conversion", "RMS value", "Formula:", "Explanation:"],
        ),
        (
            ["rlc", "parallel", "--R", "1000", "--L", "0.1", "--C", "10e-6", "--f", "159.15494309189535"],
            ["Parallel RLC impedance", "Admittance", "Quality factor Q", "Formula:"],
        ),
        (
            ["rlc", "half-power", "series", "--R", "10", "--L", "0.1", "--C", "10e-6"],
            ["Series RLC half-power frequencies", "Lower frequency", "Upper frequency", "Formula:"],
        ),
        (
            ["rlc", "half-power", "parallel", "--R", "1000", "--L", "0.1", "--C", "10e-6"],
            ["Parallel RLC half-power frequencies", "Lower frequency", "Upper frequency", "Formula:"],
        ),
    ],
)
def test_new_cli_commands_print_formula_result_and_explanation(argv, expected_snippets, capsys):
    exit_code = main(argv)

    output = capsys.readouterr().out

    assert exit_code == 0
    for snippet in expected_snippets:
        assert snippet in output


def test_cli_rejects_mismatched_divider_impedance_parts(capsys):
    with pytest.raises(SystemExit) as exc_info:
        main(
            [
                "divider",
                "voltage",
                "--V-real",
                "12",
                "--V-imag",
                "0",
                "--Z-real",
                "2",
                "--Z-imag",
                "0",
                "--Z-real",
                "4",
            ]
        )

    captured = capsys.readouterr()

    assert exc_info.value.code == 2
    assert "same number of --Z-real and --Z-imag values" in captured.err


def test_cli_reports_formula_input_errors_without_traceback(capsys):
    with pytest.raises(SystemExit) as exc_info:
        main(["impedance", "capacitor", "--C", "0", "--f", "1000"])

    captured = capsys.readouterr()

    assert exc_info.value.code == 2
    assert "C must be greater than zero" in captured.err
    assert "Traceback" not in captured.err
